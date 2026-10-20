# Klinik

Kasus C1 dan C2 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.G), ditulis dalam notasi acuan dengan inti dan pustaka hitung. Aturan C1
sama dengan contoh klinik di [`00-contoh-bentuk.md`](00-contoh-bentuk.md);
di sini bulan klaimnya mengikuti uji kertas.

## C1. Tanggungan asuransi dengan plafon tahunan

```uniti
modul kertas/c1@v1

konsep Polis
konsep Klaim

sifat polis : rujukan Polis
sifat tanggal : tanggal
sifat jumlah : angka (uang, bertambah)
sifat mulai : tanggal
sifat selesai : tanggal
sifat plafon : angka (uang, posisi)

berlaku untuk Polis:
  mulai        wajib
  selesai      wajib
  plafon

berlaku untuk Klaim:
  polis        wajib
  tanggal      wajib
  jumlah       wajib

bantu Polis.pembayaran : kumpulan:
  lipat(semua(Klaim, k: k.polis = ini
                        dan k.tanggal dalam rentang(ini.mulai, ini.selesai)),
        urut: k: k.tanggal,
        awal: {sisa_plafon: ini.plafon, bayar: []},
        langkah: (a, k):
          misalkan b = terkecil(k.jumlah × 80%, a.sisa_plafon)
          {sisa_plafon: a.sisa_plafon − b,
           bayar: tambah_akhir(a.bayar, {klaim: k, jumlah: b})}
  ).bayar

hitungan Klaim.dibayar : angka (uang, bertambah), tertutup:
  jumlah(ini.polis.pembayaran, b: jika b.klaim = ini maka b.jumlah selain itu 0 IDR)

contoh klaim_februari
  macam        hitung
  nama         Klaim pertama ditanggung 80%
  penjelasan   Klaim 5.000.000 pada Februari: 80% = 4.000.000. Plafon tinggal
               6.000.000.
  zona         WIB
  fakta        dicatat 20 Okt 2026 09.00
    p1   jenis    Polis            berlaku 1 Jan 2026
    p1   mulai    1 Jan 2026       berlaku 1 Jan 2026
    p1   selesai  1 Jan 2027       berlaku 1 Jan 2026
    p1   plafon   10.000.000 IDR   berlaku 1 Jan 2026
    k1   jenis    Klaim            berlaku 10 Feb 2026
    k1   polis    p1               berlaku 10 Feb 2026
    k1   tanggal  10 Feb 2026      berlaku 10 Feb 2026
    k1   jumlah   5.000.000 IDR    berlaku 10 Feb 2026
    k2   jenis    Klaim            berlaku 15 Mei 2026
    k2   polis    p1               berlaku 15 Mei 2026
    k2   tanggal  15 Mei 2026      berlaku 15 Mei 2026
    k2   jumlah   6.000.000 IDR    berlaku 15 Mei 2026
    k3   jenis    Klaim            berlaku 20 Agu 2026
    k3   polis    p1               berlaku 20 Agu 2026
    k3   tanggal  20 Agu 2026      berlaku 20 Agu 2026
    k3   jumlah   3.000.000 IDR    berlaku 20 Agu 2026
    k4   jenis    Klaim            berlaku 5 Okt 2026
    k4   polis    p1               berlaku 5 Okt 2026
    k4   tanggal  5 Okt 2026       berlaku 5 Okt 2026
    k4   jumlah   1.000.000 IDR    berlaku 5 Okt 2026
  tanya        k1.dibayar   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        4.000.000 IDR

contoh klaim_mei
  macam        hitung
  nama         Klaim kedua masih di bawah plafon
  penjelasan   Klaim 6.000.000 pada Mei: 80% = 4.800.000, masih di bawah sisa
               plafon 6.000.000. Plafon tinggal 1.200.000.
  zona         WIB
  fakta        sama dengan klaim_februari
  tanya        k2.dibayar   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        4.800.000 IDR

contoh klaim_agustus
  macam        hitung
  nama         Klaim ketiga dibayar sisa plafon
  penjelasan   Klaim 3.000.000 pada Agustus: 80% = 2.400.000, tetapi sisa
               plafon tinggal 1.200.000.
  zona         WIB
  fakta        sama dengan klaim_februari
  tanya        k3.dibayar   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        1.200.000 IDR

contoh klaim_oktober
  macam        hitung
  nama         Plafon sudah habis
  penjelasan   Klaim 1.000.000 pada Oktober dibayar 0.
  zona         WIB
  fakta        sama dengan klaim_februari
  tanya        k4.dibayar   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        0 IDR
```

## C2. Waktu tunggu pasien

`median` dan `rata` adalah bantu pustaka, dan bantu tidak menerima pengikat.
Waktu tunggu setiap kunjungan dibentuk dulu dengan `tiap`.

```uniti
modul kertas/c2@v1
  pakai uniti/hitung@v0

konsep Klinik
konsep Kunjungan

sifat klinik : rujukan Klinik
sifat datang : saat
sifat dipanggil : saat

berlaku untuk Kunjungan:
  klinik       wajib
  datang       wajib
  dipanggil

bantu Klinik.waktu_tunggu(periode) : kumpulan:
  tiap(semua(Kunjungan, k: k.klinik = ini dan k.datang dalam periode),
       k: selisih(k.datang, k.dipanggil, menit))

hitungan Klinik.waktu_tunggu_median(periode) : angka (lama_waktu, posisi), tertutup:
  median(ini.waktu_tunggu(periode))

hitungan Klinik.waktu_tunggu_rata(periode) : angka (lama_waktu, posisi), tertutup:
  rata(ini.waktu_tunggu(periode))

contoh median_lima_kunjungan
  macam        hitung
  nama         Median waktu tunggu
  penjelasan   Waktu tunggu 10, 25, 15, 40, dan 20 menit. Diurutkan 10, 15,
               20, 25, 40; nilai tengahnya 20 menit.
  zona         WIB
  fakta        dicatat 9 Okt 2026 17.00
    kl   jenis      Klinik                 berlaku 1 Jan 2026
    v1   jenis      Kunjungan              berlaku 9 Okt 2026
    v1   klinik     kl                     berlaku 9 Okt 2026
    v1   datang     9 Okt 2026 08.00       berlaku 9 Okt 2026
    v1   dipanggil  9 Okt 2026 08.10       berlaku 9 Okt 2026
    v2   jenis      Kunjungan              berlaku 9 Okt 2026
    v2   klinik     kl                     berlaku 9 Okt 2026
    v2   datang     9 Okt 2026 08.20       berlaku 9 Okt 2026
    v2   dipanggil  9 Okt 2026 08.45       berlaku 9 Okt 2026
    v3   jenis      Kunjungan              berlaku 9 Okt 2026
    v3   klinik     kl                     berlaku 9 Okt 2026
    v3   datang     9 Okt 2026 09.00       berlaku 9 Okt 2026
    v3   dipanggil  9 Okt 2026 09.15       berlaku 9 Okt 2026
    v4   jenis      Kunjungan              berlaku 9 Okt 2026
    v4   klinik     kl                     berlaku 9 Okt 2026
    v4   datang     9 Okt 2026 09.30       berlaku 9 Okt 2026
    v4   dipanggil  9 Okt 2026 10.10       berlaku 9 Okt 2026
    v5   jenis      Kunjungan              berlaku 9 Okt 2026
    v5   klinik     kl                     berlaku 9 Okt 2026
    v5   datang     9 Okt 2026 10.30       berlaku 9 Okt 2026
    v5   dipanggil  9 Okt 2026 10.50       berlaku 9 Okt 2026
  tanya        kl.waktu_tunggu_median(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        20 menit

contoh rata_lima_kunjungan
  macam        hitung
  nama         Rata-rata waktu tunggu
  penjelasan   (10 + 25 + 15 + 40 + 20) ÷ 5 = 22 menit.
  zona         WIB
  fakta        sama dengan median_lima_kunjungan
  tanya        kl.waktu_tunggu_rata(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        22 menit

contoh median_enam_kunjungan
  macam        hitung
  nama         Titik batas: median untuk banyak data genap
  penjelasan   Kunjungan keenam menunggu 30 menit. Diurutkan 10, 15, 20, 25,
               30, 40; median adalah rata-rata dua nilai tengah:
               (20 + 25) ÷ 2 = 22,5 menit.
  zona         WIB
  fakta        dicatat 9 Okt 2026 17.00
    kl   jenis      Klinik                 berlaku 1 Jan 2026
    v1   jenis      Kunjungan              berlaku 9 Okt 2026
    v1   klinik     kl                     berlaku 9 Okt 2026
    v1   datang     9 Okt 2026 08.00       berlaku 9 Okt 2026
    v1   dipanggil  9 Okt 2026 08.10       berlaku 9 Okt 2026
    v2   jenis      Kunjungan              berlaku 9 Okt 2026
    v2   klinik     kl                     berlaku 9 Okt 2026
    v2   datang     9 Okt 2026 08.20       berlaku 9 Okt 2026
    v2   dipanggil  9 Okt 2026 08.45       berlaku 9 Okt 2026
    v3   jenis      Kunjungan              berlaku 9 Okt 2026
    v3   klinik     kl                     berlaku 9 Okt 2026
    v3   datang     9 Okt 2026 09.00       berlaku 9 Okt 2026
    v3   dipanggil  9 Okt 2026 09.15       berlaku 9 Okt 2026
    v4   jenis      Kunjungan              berlaku 9 Okt 2026
    v4   klinik     kl                     berlaku 9 Okt 2026
    v4   datang     9 Okt 2026 09.30       berlaku 9 Okt 2026
    v4   dipanggil  9 Okt 2026 10.10       berlaku 9 Okt 2026
    v5   jenis      Kunjungan              berlaku 9 Okt 2026
    v5   klinik     kl                     berlaku 9 Okt 2026
    v5   datang     9 Okt 2026 10.30       berlaku 9 Okt 2026
    v5   dipanggil  9 Okt 2026 10.50       berlaku 9 Okt 2026
    v6   jenis      Kunjungan              berlaku 9 Okt 2026
    v6   klinik     kl                     berlaku 9 Okt 2026
    v6   datang     9 Okt 2026 11.00       berlaku 9 Okt 2026
    v6   dipanggil  9 Okt 2026 11.30       berlaku 9 Okt 2026
  tanya        kl.waktu_tunggu_median(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 31 Okt 2026
  hasil        22,5 menit
```
