# Pinjaman

Kasus J1 sampai J3 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.F), ditulis dalam notasi acuan dengan inti dan pustaka hitung.

## J1. Bunga majemuk

`pangkat` di inti hanya untuk pangkat bilangan bulat, jadi tenornya bilangan
bulat tanpa satuan.

```uniti
modul kertas/j1@v1
  pakai uniti/hitung@v1

konsep Pinjaman

sifat pokok : angka (uang, posisi)
sifat bunga_bulanan : angka (posisi)
sifat tenor_bulan : angka (posisi)

berlaku untuk Pinjaman:
  pokok          wajib
  bunga_bulanan  wajib
  tenor_bulan    wajib

hitungan Pinjaman.nilai_akhir : angka (uang, posisi), tertutup:
  bulatkan(ini.pokok × pangkat(1 + ini.bunga_bulanan, ini.tenor_bulan), 1 IDR, biasa)

contoh majemuk_setahun
  macam        hitung
  nama         Bunga 1% sebulan selama 12 bulan
  penjelasan   10.000.000 × 1,01¹² = 11.268.250,30…, dibulatkan menjadi
               11.268.250.
  zona         WIB
  fakta        dicatat 1 Jan 2026 09.00
    p1   jenis          Pinjaman         berlaku 1 Jan 2026
    p1   pokok          10.000.000 IDR   berlaku 1 Jan 2026
    p1   bunga_bulanan  1%               berlaku 1 Jan 2026
    p1   tenor_bulan    12               berlaku 1 Jan 2026
  tanya        p1.nilai_akhir   T: 1 Jan 2026   D: 1 Jan 2026 12.00
  hasil        11.268.250 IDR
```

## J2. Bunga harian atas saldo yang berubah

Saldo adalah sifat hitungan, dibaca untuk setiap hari dengan `pada`. Periode
Oktober adalah rentang 1 Oktober sampai sebelum 1 November.

```uniti
modul kertas/j2@v1
  pakai uniti/hitung@v1

konsep Pinjaman
konsep Pembayaran

sifat pokok : angka (uang, posisi)
sifat bunga_tahunan : angka (posisi)
sifat pinjaman : rujukan Pinjaman
sifat jumlah : angka (uang, berkurang)

berlaku untuk Pinjaman:
  pokok          wajib
  bunga_tahunan  wajib

berlaku untuk Pembayaran:
  pinjaman     wajib
  jumlah       wajib

hitungan Pinjaman.saldo : angka (uang, posisi), tertutup:
  ini.pokok − jumlah(semua(Pembayaran, b: b.pinjaman = ini), b: b.jumlah)

hitungan Pinjaman.bunga(periode) : angka (uang, bertambah), tertutup:
  bulatkan(jumlah(deret(periode, langkah: 1 hari),
                  h: pada(h, ini.saldo) × ini.bunga_tahunan ÷ 365),
           1 IDR, biasa)

contoh bunga_oktober
  macam        hitung
  nama         Bunga Oktober
  penjelasan   Saldo 10.000.000 selama 10 hari, lalu 8.000.000 selama
               21 hari sesudah dibayar 2.000.000 pada 11 Oktober.
               (10.000.000 × 10 + 8.000.000 × 21) × 0,12 ÷ 365 =
               88.109,589…, dibulatkan menjadi 88.110.
  zona         WIB
  fakta        dicatat 11 Okt 2026 15.00
    p1   jenis          Pinjaman         berlaku 1 Okt 2026
    p1   pokok          10.000.000 IDR   berlaku 1 Okt 2026
    p1   bunga_tahunan  12%              berlaku 1 Okt 2026
    b1   jenis          Pembayaran       berlaku 11 Okt 2026
    b1   pinjaman       p1               berlaku 11 Okt 2026
    b1   jumlah         2.000.000 IDR    berlaku 11 Okt 2026
  tanya        p1.bunga(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 1 Nov 2026
  hasil        88.110 IDR
```

## J3. Pembayaran untuk cicilan tertua lebih dulu

Uji kertas hanya menceritakan aturannya. Di sini ditulis utuh: `lipat` atas
pembayaran menurut tanggal, dan setiap pembayaran dibagikan dengan `lipat` di
dalamnya, atas cicilan menurut jatuh tempo. Sisa cicilan disimpan sebagai
kumpulan rekaman `{cicilan, sisa}`.

```uniti
modul kertas/j3@v1

konsep Pinjaman
konsep Cicilan
konsep Pembayaran

sifat pinjaman : rujukan Pinjaman
sifat jatuh_tempo : tanggal
sifat tanggal : tanggal
sifat jumlah : angka (uang, posisi)

berlaku untuk Cicilan:
  pinjaman     wajib
  jatuh_tempo  wajib
  jumlah       wajib

berlaku untuk Pembayaran:
  pinjaman     wajib
  tanggal      wajib
  jumlah       wajib

bantu Pinjaman.sisa_cicilan : kumpulan:
  lipat(semua(Pembayaran, b: b.pinjaman = ini),
        urut: b: b.tanggal,
        awal: lipat(semua(Cicilan, c: c.pinjaman = ini),
                    urut: c: c.jatuh_tempo,
                    awal: [],
                    langkah: (s, c): tambah_akhir(s, {cicilan: c, sisa: c.jumlah})),
        langkah: (daftar, b): bayarkan(daftar, b.jumlah))

bantu bayarkan(daftar, n) : kumpulan:
  lipat(daftar,
        awal: {uang: n, hasil: []},
        langkah: (a, d):
          misalkan ambil = terkecil(d.sisa, a.uang)
          {uang: a.uang − ambil, hasil: tambah_akhir(a.hasil, d dengan sisa = d.sisa − ambil)}
  ).hasil

hitungan Cicilan.sisa : angka (uang, posisi), tertutup:
  jumlah(ini.pinjaman.sisa_cicilan, d: jika d.cicilan = ini maka d.sisa selain itu 0 IDR)

contoh c1_lunas
  macam        hitung
  nama         Cicilan tertua lunas lebih dulu
  penjelasan   Pembayaran 1.500.000 pada 5 Oktober melunasi C1 dan
               500.000 dari C2.
  zona         WIB
  fakta        dicatat 20 Okt 2026 15.00
    p1   jenis        Pinjaman        berlaku 1 Agu 2026
    c1   jenis        Cicilan         berlaku 1 Agu 2026
    c1   pinjaman     p1              berlaku 1 Agu 2026
    c1   jatuh_tempo  1 Sep 2026      berlaku 1 Agu 2026
    c1   jumlah       1.000.000 IDR   berlaku 1 Agu 2026
    c2   jenis        Cicilan         berlaku 1 Agu 2026
    c2   pinjaman     p1              berlaku 1 Agu 2026
    c2   jatuh_tempo  1 Okt 2026      berlaku 1 Agu 2026
    c2   jumlah       1.000.000 IDR   berlaku 1 Agu 2026
    c3   jenis        Cicilan         berlaku 1 Agu 2026
    c3   pinjaman     p1              berlaku 1 Agu 2026
    c3   jatuh_tempo  1 Nov 2026      berlaku 1 Agu 2026
    c3   jumlah       1.000.000 IDR   berlaku 1 Agu 2026
    b1   jenis        Pembayaran      berlaku 5 Okt 2026
    b1   pinjaman     p1              berlaku 5 Okt 2026
    b1   tanggal      5 Okt 2026      berlaku 5 Okt 2026
    b1   jumlah       1.500.000 IDR   berlaku 5 Okt 2026
    b2   jenis        Pembayaran      berlaku 20 Okt 2026
    b2   pinjaman     p1              berlaku 20 Okt 2026
    b2   tanggal      20 Okt 2026     berlaku 20 Okt 2026
    b2   jumlah       800.000 IDR     berlaku 20 Okt 2026
  tanya        c1.sisa   T: 10 Okt 2026   D: 20 Okt 2026 16.00
  hasil        0 IDR

contoh c2_sisa_sesudah_pembayaran_pertama
  macam        hitung
  nama         Sisa C2 sesudah pembayaran pertama
  penjelasan   1.500.000 − 1.000.000 untuk C1 = 500.000 untuk C2, sisa
               500.000.
  zona         WIB
  fakta        sama dengan c1_lunas
  tanya        c2.sisa   T: 10 Okt 2026   D: 20 Okt 2026 16.00
  hasil        500.000 IDR

contoh c2_lunas_sesudah_pembayaran_kedua
  macam        hitung
  nama         C2 lunas sesudah pembayaran kedua
  penjelasan   Pembayaran 800.000 pada 20 Oktober melunasi sisa C2, 500.000.
  zona         WIB
  fakta        sama dengan c1_lunas
  tanya        c2.sisa   T: 25 Okt 2026   D: 20 Okt 2026 16.00
  hasil        0 IDR

contoh c3_sisa_sesudah_pembayaran_kedua
  macam        hitung
  nama         C3 ikut dicicil sebelum jatuh tempo
  penjelasan   Sisa 300.000 dari pembayaran kedua masuk ke C3, yang belum
               jatuh tempo: 1.000.000 − 300.000 = 700.000.
  zona         WIB
  fakta        sama dengan c1_lunas
  tanya        c3.sisa   T: 25 Okt 2026   D: 20 Okt 2026 16.00
  hasil        700.000 IDR
```
