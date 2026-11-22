# Bab 15: Capstone Project

File pendukung Bab 15. Skripnya mengukur keadaan awal tiga sistem RAG milik
penulis, yaitu Exim, DJP, dan Akreditasi, sebelum satu baris pun diubah.
Seluruhnya hanya memakai pustaka standar Python, ditambah Chrome untuk
pengukuran render.

| Sistem | Layanan | Repositori |
| --- | --- | --- |
| Exim, ekspor impor | <https://exim.ayolearn.stream> | <https://github.com/alfa-yohannis/exim> |
| DJP, perpajakan | <https://pajak.ayolearn.stream> | <https://github.com/alfa-yohannis/djp> |
| Akreditasi | <https://akreditasi.ayolearn.stream> | <https://github.com/alfa-yohannis/akreditasi> |

Pengukuran di sini bersifat mengamati. Skrip hanya membaca file di klon lokal
dan membuka halaman uji dari disk, tanpa *request* ke layanan mana pun. Uji
beban dan uji ketahanan untuk keenam judul hanya dijalankan pada klon sendiri
di `127.0.0.1`, tidak pada layanan yang *live*. Sistem milik orang lain hanya
dibebani bila sudah ada izin tertulis dari pemiliknya.

## Menyiapkan klon

```bash
cd sources/chapter15
source ../.venv/bin/activate
git clone https://github.com/alfa-yohannis/exim.git rag/exim
git clone https://github.com/alfa-yohannis/djp.git rag/djp
git clone https://github.com/alfa-yohannis/akreditasi.git rag/akreditasi
```

Direktori `rag/` dikecualikan `.gitignore`, sehingga klonnya tidak ikut
ter-*commit* ke repositori buku.

## Daftar file

| File | Kegunaannya |
| --- | --- |
| `pengukur.py` | Alat bersama: membaca komit tanpa git, mencari dan menjalankan Chrome tanpa jendela, serta meringkas sebaran menjadi median, persentil ke-95, dan nilai terbesar |
| `ukur-permukaan.py` | Membaca kode ketiga sistem, lalu mencetak modul, fungsi uji, rute, header keamanan, *sink* HTML, *render* ulang tiap token, aliran yang dapat disambung, masa berlaku sesi, *workflow* CI, dan ukuran JavaScript |
| `ukur-render-aliran.py` | Mengukur lama tiap pembaruan ketika jawaban di-*render* ulang pada tiap token, memakai marked dan DOMPurify milik repositori yang diukur |
| `render-aliran.js` | Pengukur di sisi browser yang meniru `appendText`, `MarkdownRenderer`, dan `CitationLinker` pada `web/app.js` ketiga sistem |
| `jawaban-contoh.md` | Contoh jawaban berformat markdown yang dialirkan `ukur-render-aliran.py`. Isinya rekaan dan netral, yang ditiru hanya bentuknya |

## Keluaran yang menjadi acuan

Angka di bawah berasal dari klon pada komit yang tercetak di baris kedua.
Angka itu bergantung pada komit, bukan pada komputernya, sehingga hasilnya
berubah bila repositorinya berubah. Yang dilaporkan adalah pola
perbandingannya.

```
python3 ukur-permukaan.py rag/exim rag/djp rag/akreditasi
# Ukuran                            exim         djp  akreditasi
# Komit                          94a5fa7     a26baa1     c454e54
# Modul Python di app/                23          21          19
# Baris Python di app/              9884        8427        7189
# Fungsi uji                         510         416         372
# Rute HTTP                           22          22          20
# Rute tanpa sesi                      5           5           5
# Header keamanan dipasang      0 dari 6    0 dari 6    0 dari 6
# Sink HTML di web/                   24          19          19
# Render ulang tiap token             ya          ya          ya
# Aliran dapat disambung              ya          ya       tidak
# Masa berlaku sesi (jam)             12          12          12
# Workflow CI                          0           0           0
# JavaScript (KB)                  234.0       158.9       140.4
# JavaScript gzip (KB)              68.1        47.1        41.8
```

`ukur-render-aliran.py` belum punya keluaran acuan. Skrip itu dijalankan
dengan `python3 ukur-render-aliran.py rag/exim`, mengulang tiap panjang
jawaban 30 kali, dan angka kedua di perintahnya mengganti jumlah ulangan.

## Pemetaan judul ke file pengukuran

| Judul | Keadaan awal yang dibaca | File yang dipakai |
| --- | --- | --- |
| 1, render jawaban yang dialirkan | *Render* ulang tiap token, lama tiap pembaruan | `ukur-permukaan.py`, `ukur-render-aliran.py` |
| 2, aliran jawaban yang dapat disambung | Aliran dapat disambung | `ukur-permukaan.py` |
| 3, *semantic cache* terverifikasi | TTFT dan *hit ratio*, diukur saat sistem berjalan | dibuat kelompok |
| 4, pertahanan berlapis atas keluaran model | *Sink* HTML, header keamanan | `ukur-permukaan.py` |
| 5, pencabutan sesi *stateless* | Masa berlaku sesi, rute tanpa sesi | `ukur-permukaan.py` |
| 6, *gate* mutu pencarian di CI | *Workflow* CI, fungsi uji | `ukur-permukaan.py` |
