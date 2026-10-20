# Kamus pertama dipakai dua domain

Tahap 6 ([`isi/README.md`](../../../isi/README.md) §7, kriteria 3). Toko
penyewaan dan sekolah memakai kamus yang sama: pihak, barang, dan pembayaran
([`isi/kamus/`](../../../isi/kamus/)).

Yang diperlihatkan:
- **peran sebagai rujukan.** Penyewa dan siswa bukan konsep. Keduanya rujukan
  ke Orang dari kamus (KONSEP-13);
- **sifat tambahan dari pihak lain.** Toko dan sekolah masing-masing menambah
  sifat ke Pembayaran milik kamus, tanpa mengubah kamus, dan tanpa membuatnya
  wajib (KONSEP-7, KONSEP-8);
- **sifat hitungan untuk konsep kamus.** Sekolah menulis sifat hitungan untuk
  Orang;
- **sifat wajib kamus berlaku di semua pemakai.** Pembayaran tanpa jumlah
  ditolak, di modul mana pun ia dicatat (KONSEP-18).

Jumlah pembayaran di kamus tanpa arah. Toko dan sekolah sama-sama penerima,
jadi keduanya menghitung pembayaran sebagai uang masuk.

```uniti
modul kemah-ceria/sewa@v1
  pakai uniti/pihak@v1
  pakai uniti/barang@v1
  pakai uniti/pembayaran@v1

konsep Sewa

sifat penyewa : rujukan Orang
sifat mulai : tanggal
sifat selesai : tanggal
sifat sewa : rujukan Sewa

berlaku untuk Sewa:
  barang       wajib
  penyewa      wajib
  mulai        wajib
  selesai      wajib

berlaku untuk Pembayaran:
  sewa

hitungan Sewa.terbayar : angka (uang, bertambah), tertutup:
  jumlah(semua(Pembayaran, p: p.sewa = ini), p: p.jumlah)

contoh sewa_terbayar
  macam        hitung
  nama         Sewa yang dibayar dua kali
  penjelasan   Budi membayar sewa tenda 200.000 tunai dan 100.000 dengan
               transfer: 300.000. Pembayaran 50.000 untuk sewa lain tidak
               ikut.
  zona         WIB
  fakta        dicatat 10 Okt 2026 17.00
    budi  jenis       Orang                  berlaku 1 Jan 2026
    sari  jenis       Orang                  berlaku 1 Jan 2026
    tenda jenis       Barang                 berlaku 1 Jan 2026
    r1    jenis       Sewa                   berlaku 5 Okt 2026
    r1    barang      tenda                  berlaku 5 Okt 2026
    r1    penyewa     budi                   berlaku 5 Okt 2026
    r1    mulai       5 Okt 2026             berlaku 5 Okt 2026
    r1    selesai     8 Okt 2026             berlaku 5 Okt 2026
    r2    jenis       Sewa                   berlaku 6 Okt 2026
    r2    barang      tenda                  berlaku 6 Okt 2026
    r2    penyewa     sari                   berlaku 6 Okt 2026
    r2    mulai       9 Okt 2026             berlaku 6 Okt 2026
    r2    selesai     10 Okt 2026            berlaku 6 Okt 2026
    b1    jenis       Pembayaran             berlaku 5 Okt 2026
    b1    sewa        r1                     berlaku 5 Okt 2026
    b1    jumlah      200.000 IDR            berlaku 5 Okt 2026
    b1    cara_bayar  tunai                  berlaku 5 Okt 2026
    b2    jenis       Pembayaran             berlaku 8 Okt 2026
    b2    sewa        r1                     berlaku 8 Okt 2026
    b2    jumlah      100.000 IDR            berlaku 8 Okt 2026
    b2    cara_bayar  transfer               berlaku 8 Okt 2026
    b3    jenis       Pembayaran             berlaku 6 Okt 2026
    b3    sewa        r2                     berlaku 6 Okt 2026
    b3    jumlah      50.000 IDR             berlaku 6 Okt 2026
  tanya        r1.terbayar   T: 10 Okt 2026   D: 10 Okt 2026 18.00
  hasil        300.000 IDR

contoh pembayaran_tanpa_jumlah
  macam        tolak
  nama         Pembayaran tanpa jumlah
  penjelasan   Jumlah wajib untuk setiap pembayaran menurut kamus, walaupun
               toko yang mencatatnya.
  zona         WIB
  fakta        sama dengan sewa_terbayar
  aksi         dicatat 11 Okt 2026 09.00, pelaku sari
    b4    jenis       Pembayaran             berlaku 11 Okt 2026
    b4    sewa        r2                     berlaku 11 Okt 2026
    b4    cara_bayar  tunai                  berlaku 11 Okt 2026
  hasil        ditolak oleh KONSEP-18, hal b4

modul tunas-bangsa/spp@v1
  pakai uniti/pihak@v1
  pakai uniti/pembayaran@v1

sifat siswa : rujukan Orang

berlaku untuk Pembayaran:
  siswa

hitungan Orang.spp_dibayar(periode) : angka (uang, bertambah), tertutup:
  jumlah(semua(Pembayaran, p: p.siswa = ini dan p.tanggal dalam periode), p: p.jumlah)

contoh spp_oktober
  macam        hitung
  nama         SPP yang dibayar seorang siswa di bulan Oktober
  penjelasan   Ani membayar SPP September dan Oktober, masing-masing
               500.000. Yang dibayar di bulan Oktober hanya 500.000.
               Pembayaran Dimas tidak ikut.
  zona         WIB
  fakta        dicatat 31 Okt 2026 17.00
    ani   jenis       Orang                  berlaku 1 Jan 2026
    dimas jenis       Orang                  berlaku 1 Jan 2026
    s1    jenis       Pembayaran             berlaku 7 Sep 2026
    s1    siswa       ani                    berlaku 7 Sep 2026
    s1    jumlah      500.000 IDR            berlaku 7 Sep 2026
    s1    tanggal     7 Sep 2026             berlaku 7 Sep 2026
    s2    jenis       Pembayaran             berlaku 6 Okt 2026
    s2    siswa       ani                    berlaku 6 Okt 2026
    s2    jumlah      500.000 IDR            berlaku 6 Okt 2026
    s2    tanggal     6 Okt 2026             berlaku 6 Okt 2026
    s3    jenis       Pembayaran             berlaku 8 Okt 2026
    s3    siswa       dimas                  berlaku 8 Okt 2026
    s3    jumlah      500.000 IDR            berlaku 8 Okt 2026
    s3    tanggal     8 Okt 2026             berlaku 8 Okt 2026
  tanya        ani.spp_dibayar(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 31 Okt 2026 18.00
  hasil        500.000 IDR
```

Sekolah tidak memasang modul toko, jadi sifat `sewa` tidak berlaku bagi
pembayaran di sekolah. Toko juga tidak melihat sifat `siswa` (KONSEP-7).
