# Tata Cara Penulisan

Berkas ini merangkum perbaikan yang dikerjakan pada penyuntingan Bab 10 dan
Sesi 10, 15 November 2026, dalam bentuk aturan yang berlaku untuk bab dan
deck lain. Aturan dasar penulisan ada di `CLAUDE.md`; berkas ini menambahkan
hal-hal yang baru ketahuan saat naskah dibaca ulang kalimat demi kalimat.

## 1. Konteks lebih dahulu

1. Tidak ada tabel, listing, gambar, atau angka yang muncul tanpa kalimat
   pembuka. Kalimat itu menyebut apa yang ditampilkan, diukur dengan apa,
   dan mengapa ditampilkan di situ.
2. Seksi yang dibuka dengan potongan kode atau perintah diberi satu slide
   atau satu paragraf pengantar lebih dahulu. Pembaca yang baru masuk ke
   seksi itu tidak punya cara menebak isinya.
3. Data yang dipakai contoh disebut sebelum hasilnya. Tabel hasil yang
   memuat nama pengguna, peran, pemilik data, atau nomor record tidak dapat
   dibaca bila daftar datanya belum pernah ditampilkan.
4. Judul slide pemisah seksi yang hanya mengulang nama seksi, tanpa
   menambah keterangan, boleh dihapus.
5. Ringkasan materi diletakkan sesudah seluruh seksi materi dan sebelum
   bagian persiapan latihan, sehingga bagian latihan berdiri sebagai satu
   blok di akhir.
6. Ringkasan ditulis konseptual. Angka hasil pengukuran sudah ada di
   tabelnya, dan mengulangnya di ringkasan menggantikan pesan dengan daftar
   bilangan.
7. Sesudah slide tujuan pembelajaran dipasang satu slide kasus: keadaan
   nyata yang dihadapi, apa yang dirasakan pemakainya, dan pertanyaan yang
   dijawab pertemuan itu. Kasusnya memakai cerita yang sama di seluruh buku,
   sehingga tiap bab terbaca sebagai kelanjutan, bukan contoh lepas.
8. Tiap slide latihan dibuka dengan satu kalimat yang menyebut apa yang
   dibuktikan latihan tersebut.

## 2. Istilah dijelaskan sebelum dipakai

9. Tiap istilah penting mendapat satu slide atau satu paragraf definisi
   sebelum slide yang memakainya, dengan pola judul "X Itu Apa".
10. Definisinya menyebut tiga hal: apa barangnya, apa gunanya, dan apa
   akibatnya bila dipilih.
11. Tiap definisi diikuti sekurangnya dua contoh yang cukup berbeda, yaitu
   satu dari demo bab tersebut dan satu dari keadaan yang dikenal pembaca di
   luar demo.
12. Dua istilah yang sering disandingkan diberi slide sendiri-sendiri bila
   masing-masing butuh dua contoh. Satu slide berisi dua definisi sekaligus
   beserta empat contoh terlalu padat untuk dibaca.
13. Nama orang, nama layanan, dan nama data pada contoh hanya boleh dipakai
   sesudah diperkenalkan. Penjelasan yang memakai nama dari seksi
   berikutnya ditulis ulang memakai kosakata yang sudah ada di layar atau
   di halaman itu.
14. Penjelasan satu potongan kode memakai nama yang benar-benar ada di kode
   tersebut, bukan konsep yang belum terlihat di situ.

## 3. Singkatan

15. Tiap singkatan dieja penuh pada kemunculan pertama di badan teks bab itu
   atau deck itu, dengan pola "Kepanjangan (SINGKAT)".
16. Judul bab, judul seksi, judul slide, dan judul slide pemisah tidak
    dihitung sebagai kemunculan pertama. Keduanya tetap ditulis pendek.
17. Nama baku yang memuat singkatan tidak dipecah. "JSON Web Token" tetap
    utuh, dan kepanjangan JSON ditulis di kalimat lain pada slide yang sama.
18. Kepanjangan diulang di slide yang memang menjelaskan istilah itu,
    walaupun sudah pernah ditulis di slide tujuan pembelajaran.
19. Setiap singkatan baru ditambahkan ke tabel Daftar Singkatan di
    `README.md`.

## 4. Istilah Inggris lawan istilah Indonesia

20. Istilah yang janggal bila diterjemahkan tetap ditulis dalam bahasa
    Inggris dan dicetak miring. Daftar lengkapnya ada di `CLAUDE.md`.
21. Satu kata Indonesia dapat memetakan ke beberapa istilah Inggris.
    Penggantian dikerjakan per makna, bukan per kata. Kata yang sama di bab
    lain, dengan makna lain, dibiarkan.
22. Kata Indonesia yang memang lazim tetap dipakai: pengguna, peran, izin,
    server, browser, klien, data, file.
23. Istilah yang menunjuk karakter atau tanda baca tetap bahasa Indonesia,
    dan disebut jenisnya, misalnya "disambung dengan karakter titik".
24. Imbuhan bahasa Indonesia pada istilah Inggris ditulis dengan tanda
    hubung, misalnya di-*encrypt*.

## 5. Nama di kode dan keluaran program

25. Nama variabel, fungsi, dan kunci JSON memakai istilah yang sama dengan
    naskah. Bila naskah memakai *signature*, kode tidak memakai
    `tanda_tangan`.
26. Bila nama yang berganti ikut tercetak pada keluaran program, programnya
    dijalankan ulang, lalu keluaran dan angka di naskah dan slide diperbarui
    dari hasil yang baru. Keluaran lama tidak boleh tertinggal.
27. Potongan kode di naskah dan slide adalah salinan dari berkas di
    `sources/`. Potongan boleh lebih pendek, tidak boleh berbeda isinya.
28. Sesudah mengganti nama di kode, jalankan `pyflakes`, periksa panjang
    baris, dan jalankan ulang alat ukurnya.

## 6. Contoh

29. Tiap butir yang menjelaskan konsep diberi satu contoh konkret, baik
    contoh dari demo bab itu maupun contoh dunia nyata yang dikenal pembaca.
30. Contoh dunia nyata menyebut siapa pemeran tiap peran dan data apa yang
    berpindah, bukan hanya nama produknya.
31. Perbedaan dua konsep yang sering tertukar dibuktikan dengan dua
    pengukuran yang hasilnya berbeda, bukan dengan definisi yang
    dipertentangkan.
32. Contoh ditulis dengan angka dan status yang benar-benar terukur.

## 7. Kalimat yang akibatnya terbaca

33. Kalimat yang berakhir pada "sehingga" ditulis sampai akibatnya terlihat
    dalam kasus nyata. Kalimat seperti "sehingga tidak menembus batas itu"
    diganti dengan kasus yang menyebut siapa ditolak pada permintaan apa.
34. Kata ganti "-nya" dan "itu" harus punya satu acuan yang jelas di
    kalimat yang sama atau kalimat sebelumnya. Bila acuannya bisa dua,
    bendanya disebut ulang.
35. Kata kerja yang berdiri sendiri dilengkapi objeknya. "Juga dapat
    menerbitkan" ditulis menjadi "juga dapat membuat token baru atas nama
    siapa pun".
36. Kalimat penutup yang hanya mengulang isi butir di atasnya dihapus.
37. Kalimat yang diambil dari komentar kode atau dari naskah lain
    dipendekkan dengan hati-hati. Anak kalimat yang memuat alasannya ikut
    dibawa, atau kalimatnya disusun ulang dari awal. Memotong alasannya
    membuat dua pernyataan yang tersisa terbaca saling bertentangan.
38. Kata bermakna ganda dihindari pada kalimat definisi, misalnya
    "memutuskan" yang dapat dibaca sebagai mengambil keputusan atau
    memotong. Dipilih kata yang hanya punya satu arti di konteks itu,
    misalnya "menentukan".

## 8. Kutipan spesifikasi

39. Rumusan dari spesifikasi dikutip dalam bahasa aslinya, bukan
    diparafrasekan, ketika rumusan itu menjadi alasan sebuah keputusan
    rancangan.
40. Kutipan diambil dari dokumen resminya dan diperiksa langsung, bukan
    dari ingatan atau dari blog. Nomor RFC dan judulnya ikut diverifikasi.
41. Sumbernya ditambahkan ke `module/references.bib` dan disitasi di
    kalimat yang memakainya. Slide menulis nomor spesifikasinya tanpa
    `\cite`.

## 9. Gambar dan diagram urutan

42. Alur yang melibatkan tiga pihak atau lebih digambar sebagai diagram
    urutan PlantUML, bukan TikZ, karena tata letaknya dihitung sendiri.
43. Tiap panah diberi nomor urut (1), (2), dan seterusnya, dan nomornya
    dipakai ulang di teks penjelasnya.
44. Label panah ditulis sebagai kata kerja dari sisi pengirimnya, dan
    seluruh panah pada satu gambar memakai bentuk yang sama.
45. Gambar dipasang selebar teks, dan paragraf di bawahnya dibuat rata kiri
    walaupun gambarnya di tengah.
46. Peran pada gambar diberi keterangan kecil berisi istilah bakunya,
    sehingga istilah Inggrisnya tetap terbaca tanpa mengganggu judul.

## 10. Tata letak slide

47. Paragraf penjelas memakai ukuran huruf normal. Ukuran kecil hanya untuk
    keterangan di bawah tabel atau gambar.
48. Slide yang isinya terlalu sedikit diisi dengan memperbesar daftarnya dan
    menambah jarak antarbutir, bukan dengan menambah spasi kosong.
49. Slide yang isinya terlalu panjang dipecah menjadi dua slide. Potongan
    kode yang panjang boleh dipersingkat, dan keterangannya dipindah ke
    kalimat pengantar.
50. Kata kunci pada daftar tujuan pembelajaran dicetak tebal.
51. Nomor slide pada permintaan perbaikan selalu dicocokkan dengan PDF hasil
    build terakhir, karena menambah atau menghapus satu slide menggeser
    seluruh nomor sesudahnya.

## 11. Pemeriksaan sesudah menyunting

52. Setiap perubahan diikuti build ulang, tanpa menunggu kumpulan
    perubahan.
53. Hasil build diperiksa tiga hal: jumlah halaman, galat LaTeX, dan
    rujukan atau sitasi yang kosong.
54. Deck diperiksa luber dengan membaca kotak tiap kata dari
    `pdftotext -bbox`, karena beamer tidak selalu melaporkan isi yang
    melewati tepi bawah.
55. Slide yang baru ditambah atau diubah tata letaknya diperiksa dengan
    melihat hasil rendernya, bukan hanya lognya.
56. Label dan rujukan diperiksa setelah penggantian istilah masal, karena
    penggantian dapat mengenai isi `\ref{}` dan `\label{}` dan membuat build
    gagal.
