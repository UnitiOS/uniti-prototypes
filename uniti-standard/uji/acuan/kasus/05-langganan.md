# Langganan

Kasus L1 dan L2 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.E), ditulis dalam notasi acuan.

## L1. Naik paket di tengah periode

Uji kertas juga menanyakan kekurangan tagihan. Di sini tagihan yang sudah
dikirim dicatat sebagai fakta, dan kekurangannya dihitung.

```uniti
modul kertas/l1@v1

konsep Paket
konsep Langganan
konsep Tagihan

sifat harga_bulanan : angka (uang, posisi)
sifat paket : rujukan Paket
sifat langganan : rujukan Langganan
sifat tanggal : tanggal
sifat jumlah : angka (uang, bertambah)

berlaku untuk Paket:
  harga_bulanan  wajib

berlaku untuk Langganan:
  paket        wajib

berlaku untuk Tagihan:
  langganan    wajib
  tanggal      wajib
  jumlah       wajib

hitungan Langganan.biaya(periode) : angka (uang, bertambah), tertutup:
  jumlah(riwayat(ini.paket, dalam: periode),
         r: r.nilai.harga_bulanan × lama(irisan(r.rentang, periode), hari)
            ÷ lama(periode, hari))

hitungan Langganan.kekurangan(periode) : angka (uang, bertambah), tertutup:
  ini.biaya(periode)
  − jumlah(semua(Tagihan, t: t.langganan = ini dan t.tanggal dalam periode), t: t.jumlah)

contoh biaya_november
  macam        hitung
  nama         Biaya November dengan naik paket
  penjelasan   Paket Dasar 300.000 sebulan, naik ke Pro 600.000 sejak
               16 November. 15/30 × 300.000 + 15/30 × 600.000 = 450.000.
  zona         WIB
  fakta        dicatat 16 Nov 2026 10.00
    dasar     jenis          Paket          berlaku 1 Jan 2026
    dasar     harga_bulanan  300.000 IDR    berlaku 1 Jan 2026
    pro       jenis          Paket          berlaku 1 Jan 2026
    pro       harga_bulanan  600.000 IDR    berlaku 1 Jan 2026
    s1        jenis          Langganan      berlaku 1 Okt 2026
    f1: s1    paket          dasar          berlaku 1 Okt 2026
    f2: s1    paket          pro            berlaku 16 Nov 2026   mengganti f1
    t1        jenis          Tagihan        berlaku 1 Nov 2026
    t1        langganan      s1             berlaku 1 Nov 2026
    t1        tanggal        1 Nov 2026     berlaku 1 Nov 2026
    t1        jumlah         300.000 IDR    berlaku 1 Nov 2026
  tanya        s1.biaya(rentang(1 Nov 2026, 1 Des 2026))   T: 30 Nov 2026   D: 1 Des 2026
  hasil        450.000 IDR

contoh kekurangan_november
  macam        hitung
  nama         Kekurangan tagihan November
  penjelasan   300.000 sudah ditagih 1 November: 450.000 − 300.000 = 150.000.
  zona         WIB
  fakta        sama dengan biaya_november
  tanya        s1.kekurangan(rentang(1 Nov 2026, 1 Des 2026))   T: 30 Nov 2026   D: 1 Des 2026
  hasil        150.000 IDR
```

## L2. Harga pemakaian berlapis

Aturannya sama dengan G1 di [`04-penggajian.md`](04-penggajian.md); hanya isi
lapisannya yang berbeda. Lapisan pertama bertarif 0.

```uniti
modul kertas/l2@v1

konsep Pelanggan
konsep TabelHarga
konsep LapisanTarif

sifat pemakaian : angka (posisi)
sifat tabel_harga : rujukan TabelHarga
sifat tabel : rujukan TabelHarga
sifat batas_bawah : angka (posisi)
sifat batas_atas : angka (posisi)
sifat tarif : angka (uang, posisi)

berlaku untuk Pelanggan:
  pemakaian
  tabel_harga  wajib

berlaku untuk LapisanTarif:
  tabel        wajib
  batas_bawah  wajib
  batas_atas
  tarif        wajib

hitungan Pelanggan.tagihan : angka (uang, bertambah), tertutup:
  misalkan n = ini.pemakaian
  jumlah(semua(LapisanTarif, l: l.tabel = ini.tabel_harga),
         l: terbesar(0, (jika ada(l.batas_atas) maka terkecil(n, l.batas_atas)
                         selain itu n) − l.batas_bawah) × l.tarif)

contoh pemakaian_25_ribu
  macam        hitung
  nama         Tagihan untuk 25.000 panggilan
  penjelasan   1.000 pertama gratis, 9.000 berikutnya @5, sisanya 15.000 @3:
               45.000 + 45.000 = 90.000.
  zona         WIB
  fakta        dicatat 1 Nov 2026 09.00
    th    jenis        TabelHarga     berlaku 1 Jan 2026
    l1    jenis        LapisanTarif   berlaku 1 Jan 2026
    l1    tabel        th             berlaku 1 Jan 2026
    l1    batas_bawah  0              berlaku 1 Jan 2026
    l1    batas_atas   1.000          berlaku 1 Jan 2026
    l1    tarif        0 IDR          berlaku 1 Jan 2026
    l2    jenis        LapisanTarif   berlaku 1 Jan 2026
    l2    tabel        th             berlaku 1 Jan 2026
    l2    batas_bawah  1.000          berlaku 1 Jan 2026
    l2    batas_atas   10.000         berlaku 1 Jan 2026
    l2    tarif        5 IDR          berlaku 1 Jan 2026
    l3    jenis        LapisanTarif   berlaku 1 Jan 2026
    l3    tabel        th             berlaku 1 Jan 2026
    l3    batas_bawah  10.000         berlaku 1 Jan 2026
    l3    tarif        3 IDR          berlaku 1 Jan 2026
    p1    jenis        Pelanggan      berlaku 1 Okt 2026
    p1    tabel_harga  th             berlaku 1 Okt 2026
    p1    pemakaian    25.000         berlaku 31 Okt 2026
  tanya        p1.tagihan   T: 31 Okt 2026   D: 1 Nov 2026 12.00
  hasil        90.000 IDR
```
