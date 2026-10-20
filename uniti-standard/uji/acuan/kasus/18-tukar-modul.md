# Tukar modul

Tahap 7, uji singkat 7.1 ([`uji/03-uji-singkat.md`](../../03-uji-singkat.md)).
Ceritanya dari prototipe. Toko Kemah Ceria mencatat sewa dengan modul milik
Rudi, lalu pindah ke kasir SewaPro. Ada dua hal yang harus tetap benar:

- **jumlah tenda yang sedang keluar** tetap satu angka, dari sewa lama dan
  sewa baru, tanpa kolom ganda;
- **sewa lama dikembalikan lewat kasir baru.**

Di prototipe, hal kedua gagal: pengembalian di kasir baru hanya bisa menunjuk
pesanan milik kasir itu sendiri.

Dengan bentuk standar, kedua hal itu benar bila kedua modul menurunkan
konsepnya dari **konsep bersama**. Konsep bersama itu boleh milik siapa pun.
Di kasus ini pemiliknya komunitas penyewaan (`komunitas-sewa`), karena Sewa
baru dibutuhkan satu domain, sehingga belum masuk kamus (`isi/README.md` §3).
Sewa milik Rudi dan pesanan SewaPro sama-sama tergolong Sewa (KONSEP-12).
Karena itu satu aturan menghitung keduanya, dan pengembalian bersama menerima
keduanya (NILAI-16).

Kasir ketiga, SewaKilat, tidak memakai konsep bersama. Pengembaliannya
menunjuk pesanannya sendiri, sehingga sewa Rudi ditolak di sana, persis
seperti di prototipe. Bentuk tidak bisa memaksa dua pembuat yang tidak saling
kenal memakai konsep yang sama. Bentuk hanya menyediakan tempat untuk konsep
bersama itu.

```uniti
modul komunitas-sewa/dasar@v1
  pakai uniti/barang@v1

konsep Sewa
konsep Pengembalian

sifat jumlah : angka (posisi)
sifat sewa : rujukan Sewa

berlaku untuk Sewa:
  barang       wajib
  jumlah       wajib

berlaku untuk Pengembalian:
  sewa         wajib

hitungan Barang.sedang_disewa : angka (posisi), tertutup:
  jumlah(semua(Sewa, s: s.barang = ini
                        dan banyaknya(semua(Pengembalian, k: k.sewa = s)) = 0),
         s: s.jumlah)

modul rudi/penyewaan@v1
  pakai komunitas-sewa/dasar@v1

konsep SewaAlat
  label.id     Sewa alat
  induk        Sewa

modul sewapro/kasir@v1
  pakai komunitas-sewa/dasar@v1

konsep Pesanan
  label.id     Pesanan sewa
  induk        Sewa

modul sewakilat/kasir@v1
  pakai uniti/barang@v1

konsep Booking
konsep Kembali

sifat booking : rujukan Booking

berlaku untuk Kembali:
  booking      wajib

modul kemah-ceria/toko@v1
  pakai uniti/barang@v1
  pakai komunitas-sewa/dasar@v1
  pakai rudi/penyewaan@v1
  pakai sewapro/kasir@v1
  pakai sewakilat/kasir@v1

contoh tenda_keluar_dua_modul
  macam        hitung
  nama         Tenda yang sedang keluar, dari modul lama dan kasir baru
  penjelasan   Dua tenda disewa lewat modul Rudi pada 1 Oktober, sebelum
               toko pindah kasir. Satu tenda disewa lewat SewaPro pada
               6 Oktober. Pada 7 Oktober ada 3 tenda yang sedang keluar.
  zona         WIB
  fakta        dicatat 7 Okt 2026 09.00
    tenda  jenis   Barang     berlaku 1 Jan 2026
    r1     jenis   SewaAlat   berlaku 1 Okt 2026
    r1     barang  tenda      berlaku 1 Okt 2026
    r1     jumlah  2          berlaku 1 Okt 2026
    p1     jenis   Pesanan    berlaku 6 Okt 2026
    p1     barang  tenda      berlaku 6 Okt 2026
    p1     jumlah  1          berlaku 6 Okt 2026
  tanya        tenda.sedang_disewa   T: 7 Okt 2026   D: 7 Okt 2026 18.00
  hasil        3

contoh kembali_lewat_kasir_baru
  macam        terima
  nama         Sewa lama dikembalikan lewat kasir baru
  penjelasan   Sewa Rudi r1 dikembalikan lewat SewaPro. Pengembalian
               menunjuk Sewa, dan r1 tergolong Sewa karena SewaAlat
               turunannya.
  zona         WIB
  fakta        sama dengan tenda_keluar_dua_modul
  aksi         dicatat 8 Okt 2026 10.00, pelaku sari
    k1     jenis   Pengembalian  berlaku 8 Okt 2026
    k1     sewa    r1            berlaku 8 Okt 2026
  hasil        diterima

contoh tenda_keluar_sesudah_kembali
  macam        hitung
  nama         Tenda yang sedang keluar sesudah sewa lama kembali
  penjelasan   Sesudah dua tenda dari sewa r1 kembali pada 8 Oktober, yang
               masih keluar hanya satu tenda dari pesanan SewaPro.
  zona         WIB
  fakta        dicatat 8 Okt 2026 10.00
    tenda  jenis   Barang        berlaku 1 Jan 2026
    r1     jenis   SewaAlat      berlaku 1 Okt 2026
    r1     barang  tenda         berlaku 1 Okt 2026
    r1     jumlah  2             berlaku 1 Okt 2026
    p1     jenis   Pesanan       berlaku 6 Okt 2026
    p1     barang  tenda         berlaku 6 Okt 2026
    p1     jumlah  1             berlaku 6 Okt 2026
    k1     jenis   Pengembalian  berlaku 8 Okt 2026
    k1     sewa    r1            berlaku 8 Okt 2026
  tanya        tenda.sedang_disewa   T: 9 Okt 2026   D: 9 Okt 2026 18.00
  hasil        1

contoh kembali_lewat_kasir_lain
  macam        tolak
  nama         Kasir tanpa konsep bersama tidak bisa menerima sewa lama
  penjelasan   SewaKilat tidak memakai konsep Sewa bersama. Pengembaliannya
               hanya menunjuk Booking miliknya sendiri, jadi sewa Rudi r1
               ditolak.
  zona         WIB
  fakta        sama dengan tenda_keluar_dua_modul
  aksi         dicatat 8 Okt 2026 10.00, pelaku sari
    x1     jenis    Kembali  berlaku 8 Okt 2026
    x1     booking  r1       berlaku 8 Okt 2026
  hasil        ditolak oleh NILAI-16, hal x1
```

Sewa yang sudah tercatat tidak perlu dipindah atau diubah saat toko pindah
kasir. Kasir baru hanya menambah. Modul Rudi tetap dipasang, karena
pernyataan bahwa SewaAlat turunan Sewa hanya berlaku bagi organisasi yang
memasang modulnya (HUBUNGAN-5). Bila modul Rudi dilepas, r1 tidak lagi
terbaca sebagai Sewa.
