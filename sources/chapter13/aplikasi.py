"""Satu aplikasi dengan tiga cara mengirim event ke browser.

Alamat yang dilayani:
    POST /kirim          menerbitkan satu event ke seluruh subscriber
    GET  /polling?sejak= mengembalikan event sesudah nomor tertentu
    GET  /sse            aliran Server-Sent Events yang tetap terbuka
    GET  /history        seluruh event yang pernah terbit

Ketiga cara membaca event yang sama, sehingga perbedaan biayanya memang
berasal dari cara pengirimannya, bukan dari isinya. WebSocket dilayani proses
terpisah di websocket.py, karena protokolnya berbeda sejak jabat tangan.

Pemakaian (dari sources/chapter13):
    python3 aplikasi.py
"""

import json
import queue
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"
PORT = 8100
JENIS_ISI_JSON = "application/json"
JENIS_ISI_SSE = "text/event-stream"
BATAS_ISI_BYTE = 2048
# Batas queue tiap subscriber SSE. Subscriber yang tidak sanggup mengikuti
# tidak boleh membuat server menyimpan event tanpa batas.
BATAS_QUEUE_SUBSCRIBER = 100
# Jeda pengiriman baris penanda hidup. Tanpa itu, sambungan yang lama
# menganggur dapat ditutup perantara di tengah jalan, dan subscriber-nya baru
# tahu ketika event berikutnya tidak pernah tiba.
JEDA_PENANDA_HIDUP_DETIK = 15.0

# Seluruh event yang pernah terbit, dipakai cara polling, beserta
# daftar queue milik tiap subscriber SSE yang sedang tersambung.
HISTORY = []
SUBSCRIBER_QUEUE = []
LOCK = threading.Lock()


def terbitkan(isi):
  """Mencatat satu event, lalu menitipkannya ke tiap subscriber SSE.

  Pencatatan dan penitipan dilakukan di dalam satu lock, agar nomor
  event tidak pernah terlewat atau terbalik ketika dua penerbit datang
  bersamaan.
  """
  with LOCK:
    event = {"nomor": len(HISTORY) + 1, "isi": isi}
    HISTORY.append(event)
    for subscriber_queue in list(SUBSCRIBER_QUEUE):
      if subscriber_queue.qsize() < BATAS_QUEUE_SUBSCRIBER:
        subscriber_queue.put(event)
  return event


def sesudah(nomor):
  """Mengambil seluruh event yang nomornya lebih besar dari nomor itu."""
  with LOCK:
    return [satu for satu in HISTORY if satu["nomor"] > nomor]


class PenanganEvent(BaseHTTPRequestHandler):
  """Melayani penerbitan event serta kedua cara membacanya."""

  protocol_version = "HTTP/1.1"
  disable_nagle_algorithm = True

  def do_POST(self):
    """Menerima satu event baru, lalu menerbitkannya."""
    if urlparse(self.path).path != "/kirim":
      self.kirim_json(404, {"pesan": "alamat tidak dikenal"})
      return
    panjang = min(int(self.headers.get("Content-Length", "0")),
                  BATAS_ISI_BYTE)
    isi = json.loads(self.rfile.read(panjang) or b"{}")
    self.kirim_json(201, terbitkan(isi))

  def do_GET(self):
    """Melayani polling, aliran SSE, dan history event."""
    alamat = urlparse(self.path)
    if alamat.path == "/polling":
      nomor = int(parse_qs(alamat.query).get("sejak", ["0"])[0])
      self.kirim_json(200, {"event": sesudah(nomor)})
      return
    if alamat.path == "/history":
      self.kirim_json(200, {"event": sesudah(0)})
      return
    if alamat.path == "/sse":
      self.layani_sse()
      return
    self.kirim_json(404, {"pesan": "alamat tidak dikenal"})

  def layani_sse(self):
    """Membuka satu aliran SSE, lalu mengirim tiap event yang terbit.

    Sambungannya tidak ditutup sampai kliennya pergi. Karena itu panjang
    isinya tidak dapat disebutkan lebih dahulu, dan tiap event dikirim
    sebagai satu blok data yang diakhiri baris kosong.
    """
    subscriber_queue = queue.Queue()
    with LOCK:
      SUBSCRIBER_QUEUE.append(subscriber_queue)
    self.send_response(200)
    self.send_header("Content-Type", JENIS_ISI_SSE)
    self.send_header("Cache-Control", "no-store")
    self.send_header("Connection", "keep-alive")
    self.end_headers()
    try:
      while True:
        try:
          event = subscriber_queue.get(timeout=JEDA_PENANDA_HIDUP_DETIK)
        except queue.Empty:
          self.wfile.write(b": tetap hidup\n\n")
          self.wfile.flush()
          continue
        blok = (f"id: {event['nomor']}\n"
                f"data: {json.dumps(event['isi'])}\n\n")
        self.wfile.write(blok.encode())
        self.wfile.flush()
    except (BrokenPipeError, ConnectionResetError):
      pass
    finally:
      with LOCK:
        SUBSCRIBER_QUEUE.remove(subscriber_queue)

  def kirim_json(self, status, isi):
    """Mengirim satu response JSON beserta panjang isinya."""
    badan = json.dumps(isi).encode()
    self.send_response(status)
    self.send_header("Content-Type", JENIS_ISI_JSON)
    self.send_header("Content-Length", str(len(badan)))
    self.end_headers()
    self.wfile.write(badan)

  def log_message(self, format_pesan, *argumen):
    """Mematikan log bawaan, agar keluaran pengukuran tidak tenggelam."""


def main():
  """Menyalakan server event sampai dihentikan dengan Ctrl+C."""
  server = ThreadingHTTPServer((HOST, PORT), PenanganEvent)
  print(f"Melayani di http://{HOST}:{PORT}/sse dan /polling"
        "  (Ctrl+C untuk berhenti)")
  server.serve_forever()


if __name__ == "__main__":
  main()
