"""Queue job sederhana dengan pengiriman at-least-once.

Queue-nya satu file JSON, dan itu memang bukan queue untuk produksi.
Yang ditirukan di sini hanya sifat-sifat yang menentukan cara menulis
consumer: pesan tidak hilang ketika worker-nya crash, pesan yang belum
di-ack akan dikirim ulang, dan pengiriman ulang itu memakai jeda yang
berlipat.

Tiga catatan ikut disimpan. Daftar pesan memuat job yang belum
selesai, buku diproses memuat id job yang sudah pernah dikerjakan
sehingga consumer dapat menolak duplikat, dan dead letter memuat job
yang jatah percobaannya sudah habis.

Modul ini diimpor, bukan dijalankan langsung:
    python3 worker.py
"""

import json
import time
from pathlib import Path

FILE_QUEUE = Path(__file__).parent / "job_queue.json"
# Jeda percobaan pertama, lalu dilipatkan dua tiap percobaan berikutnya.
# Nilainya kecil agar seluruh daur terlihat dalam satu latihan.
JEDA_DASAR_DETIK = 0.5
# Job yang sudah dicoba sebanyak ini lalu muncul kembali dipindahkan
# ke dead letter, bukan dicoba terus.
BATAS_PERCOBAAN = 5


def muat():
  """Membaca keadaan queue, atau keadaan kosong bila filenya belum ada."""
  if not FILE_QUEUE.exists():
    return {"pesan": [], "diproses": [], "dead_letter": [], "nomor_terakhir": 0}
  return json.loads(FILE_QUEUE.read_text(encoding="utf-8"))


def simpan(keadaan):
  """Menuliskan keadaan queue ke file."""
  FILE_QUEUE.write_text(json.dumps(keadaan, indent=2), encoding="utf-8")


def kosongkan():
  """Mengosongkan queue beserta buku diproses, dipakai sebelum mengukur."""
  simpan({"pesan": [], "diproses": [], "dead_letter": [], "nomor_terakhir": 0})


def jeda_backoff(percobaan):
  """Menghitung jeda sebelum percobaan berikutnya, berlipat dua tiap kali.

  Jeda yang berlipat men-throttle percobaan, sehingga tujuan yang sedang
  bermasalah tidak dibanjiri. Percobaan pertama memakai jeda dasar, yang kedua dua kali,
  yang ketiga empat kali, dan seterusnya.
  """
  return JEDA_DASAR_DETIK * (2 ** max(0, percobaan - 1))


def kirim(jenis, isi):
  """Memasukkan satu job ke queue, lalu mengembalikan idnya."""
  keadaan = muat()
  keadaan["nomor_terakhir"] += 1
  id_pesan = f"job-{keadaan['nomor_terakhir']:04d}"
  keadaan["pesan"].append({
      "id": id_pesan,
      "jenis": jenis,
      "isi": isi,
      "percobaan": 0,
      "ready_at": time.time(),
  })
  simpan(keadaan)
  return id_pesan


def pindahkan_yang_habis(keadaan, sekarang):
  """Memindahkan job yang jatah percobaannya habis ke dead letter.

  Job yang sudah dicoba BATAS_PERCOBAAN kali lalu muncul kembali
  dianggap tidak akan berhasil. Job itu dipindahkan, bukan dicoba
  terus, agar queue-nya tidak ter-block satu job saja.
  """
  habis = [pesan for pesan in keadaan["pesan"]
           if pesan["ready_at"] <= sekarang
           and pesan["percobaan"] >= BATAS_PERCOBAAN]
  if not habis:
    return
  keadaan["pesan"] = [pesan for pesan in keadaan["pesan"]
                      if pesan not in habis]
  keadaan.setdefault("dead_letter", []).extend(habis)
  simpan(keadaan)


def ambil(sekarang):
  """Mengambil satu job yang sudah waktunya dikerjakan.

  Job yang diambil tidak langsung hilang dari queue. Ready time-nya
  di-shift sejauh jeda backoff, sehingga job itu kembali muncul bila
  worker-nya crash sebelum memanggil selesai. Di sanalah sifat at-least-once
  berasal: job dapat terkirim lebih dari sekali, dan tidak pernah
  hilang tanpa dikerjakan. Job yang jatah percobaannya habis
  dipindahkan lebih dahulu, sehingga tidak diambil lagi.
  """
  keadaan = muat()
  pindahkan_yang_habis(keadaan, sekarang)
  for pesan in keadaan["pesan"]:
    if pesan["ready_at"] <= sekarang:
      pesan["percobaan"] += 1
      pesan["ready_at"] = sekarang + jeda_backoff(pesan["percobaan"])
      simpan(keadaan)
      return dict(pesan)
  return None


def selesai(id_pesan):
  """Menghapus satu job dari queue, yaitu meng-ack job itu."""
  keadaan = muat()
  keadaan["pesan"] = [pesan for pesan in keadaan["pesan"]
                      if pesan["id"] != id_pesan]
  simpan(keadaan)


def sudah_diproses(id_pesan):
  """Memeriksa apakah satu job sudah pernah dikerjakan sampai tuntas."""
  return id_pesan in muat()["diproses"]


def tandai_diproses(id_pesan):
  """Mencatat satu job sebagai sudah dikerjakan.

  Catatan ini yang membuat consumer menjadi idempoten: pengiriman kedua
  dikenali, lalu dilewati, tanpa mengulang akibat yang sudah terjadi.
  """
  keadaan = muat()
  if id_pesan not in keadaan["diproses"]:
    keadaan["diproses"].append(id_pesan)
  simpan(keadaan)


def ringkas():
  """Merangkum keadaan queue menjadi angka yang mudah dicetak."""
  keadaan = muat()
  return {"tersisa": len(keadaan["pesan"]),
          "diproses": len(keadaan["diproses"])}
