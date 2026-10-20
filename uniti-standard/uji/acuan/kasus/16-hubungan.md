# Hubungan lintas modul

Tahap 5, uji U4 ([`uji/02-lintas-domain.md`](../../02-lintas-domain.md)),
dari contoh klinik dan kasir di 05 §4.

Kamus punya daftar terbuka `CaraBayar`. Klinik Sehat dan Apotek Ria
masing-masing menambah pilihan `bpjs` ke daftar itu, di modulnya sendiri.
Klinik Sehat menyatakan pilihannya **sama persis** dengan pilihan apotek.
Jembatan itu hanya keterangan (HUBUNGAN-9). Laporan gabungan keduanya
dihitung dengan aturan hitung yang menyebut kedua pilihan.

Klinik juga punya konsep turunan, `PembayaranKunjungan`, yang ikut terbaca
sebagai `Pembayaran` (KONSEP-12), lengkap dengan sifat-sifat induknya.

```uniti
modul uniti/pembayaran@v1

konsep Pembayaran

daftar CaraBayar, terbuka
  pilihan:
    tunai
    transfer

sifat cara_bayar : pilihan CaraBayar
sifat jumlah : angka (uang, bertambah)
sifat tanggal : tanggal

berlaku untuk Pembayaran:
  cara_bayar   wajib
  jumlah       wajib
  tanggal      wajib

modul klinik-sehat/kasir@v1
  pakai uniti/pembayaran@v1

konsep PembayaranKunjungan
  label.id     Pembayaran kunjungan
  induk        Pembayaran

pilihan bpjs ke uniti/pembayaran/CaraBayar
  label.id     BPJS Kesehatan
  sama_persis  apotek-ria/kasir/bpjs

modul apotek-ria/kasir@v1
  pakai uniti/pembayaran@v1

pilihan bpjs ke uniti/pembayaran/CaraBayar
  label.id     BPJS Kesehatan

modul klinik-sehat/laporan@v1
  pakai uniti/pembayaran@v1
  pakai klinik-sehat/kasir@v1
  pakai apotek-ria/kasir@v1

konsep Laporan

hitungan Laporan.total_bpjs(periode) : angka (uang, bertambah), tertutup:
  jumlah(semua(Pembayaran, p: (p.cara_bayar = klinik-sehat/kasir/bpjs
                               atau p.cara_bayar = apotek-ria/kasir/bpjs)
                              dan p.tanggal dalam periode),
         p: p.jumlah)

contoh bpjs_gabungan_oktober
  macam        hitung
  nama         Pembayaran BPJS klinik dan apotek
  penjelasan   Kunjungan klinik 150.000 dan obat apotek 80.000 dibayar
               dengan BPJS: 230.000. Pembayaran tunai 50.000 tidak ikut, dan
               pembayaran BPJS bulan September juga tidak.
  zona         WIB
  fakta        dicatat 31 Okt 2026 17.00
    lap  jenis       Laporan                  berlaku 1 Jan 2026
    k1   jenis       PembayaranKunjungan      berlaku 5 Okt 2026
    k1   cara_bayar  klinik-sehat/kasir/bpjs  berlaku 5 Okt 2026
    k1   jumlah      150.000 IDR              berlaku 5 Okt 2026
    k1   tanggal     5 Okt 2026               berlaku 5 Okt 2026
    a1   jenis       Pembayaran               berlaku 5 Okt 2026
    a1   cara_bayar  apotek-ria/kasir/bpjs    berlaku 5 Okt 2026
    a1   jumlah      80.000 IDR               berlaku 5 Okt 2026
    a1   tanggal     5 Okt 2026               berlaku 5 Okt 2026
    t1   jenis       Pembayaran               berlaku 7 Okt 2026
    t1   cara_bayar  tunai                    berlaku 7 Okt 2026
    t1   jumlah      50.000 IDR               berlaku 7 Okt 2026
    t1   tanggal     7 Okt 2026               berlaku 7 Okt 2026
    s1   jenis       PembayaranKunjungan      berlaku 28 Sep 2026
    s1   cara_bayar  klinik-sehat/kasir/bpjs  berlaku 28 Sep 2026
    s1   jumlah      120.000 IDR              berlaku 28 Sep 2026
    s1   tanggal     28 Sep 2026              berlaku 28 Sep 2026
  tanya        lap.total_bpjs(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 31 Okt 2026 18.00
  hasil        230.000 IDR
```

Klinik yang hanya memasang modul kasirnya sendiri tidak bisa menyebut pilihan
apotek, walaupun jembatannya menunjuk ke sana (HUBUNGAN-5). Ini diuji di
`operasi/uji_versi.py`, karena contoh yang menyebutnya adalah kesalahan
tulisan.
