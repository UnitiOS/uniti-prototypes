# Manufaktur

Kasus M1 dan M2 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.I), ditulis dalam notasi acuan. Keduanya tingkat 3: aturannya memakai
dirinya sendiri untuk hal lain, yaitu komponennya.

## M1. Kebutuhan bahan dari susunan bertingkat

```uniti
modul kertas/m1@v1

konsep Barang
konsep BarisBOM
konsep PerintahProduksi

sifat induk : rujukan Barang
sifat komponen : rujukan Barang
sifat jumlah : angka (posisi)
sifat produk : rujukan Barang

berlaku untuk BarisBOM:
  induk        wajib
  komponen     wajib
  jumlah       wajib

berlaku untuk PerintahProduksi:
  produk       wajib
  jumlah       wajib

bantu Barang.bahan_dasar : kumpulan:
  misalkan baris = semua(BarisBOM, b: b.induk = ini)
  jika banyaknya(baris) = 0
  maka [{barang: ini, jumlah: 1}]
  selain itu tiap(kelompokkan(gabung(baris, b: kalikan(b.komponen.bahan_dasar, b.jumlah)),
                              menurut: x: x.barang),
                  g: {barang: g.kunci, jumlah: jumlah(g.anggota, x: x.jumlah)})

bantu kalikan(daftar, n) : kumpulan:
  tiap(daftar, x: x dengan jumlah = x.jumlah × n)

bantu PerintahProduksi.kebutuhan : kumpulan:
  kalikan(ini.produk.bahan_dasar, ini.jumlah)

hitungan PerintahProduksi.kebutuhan_bahan(barang) : angka (posisi), tertutup:
  jumlah(ini.kebutuhan, x: jika x.barang = barang maka x.jumlah selain itu 0)

contoh pipa_untuk_sepuluh_sepeda
  macam        hitung
  nama         Pipa untuk sepuluh sepeda
  penjelasan   Sepeda = 1 rangka + 2 roda; rangka = 4 pipa; roda = 1 ban + 32
               jari-jari. Satu sepeda butuh 4 pipa, jadi 10 sepeda butuh 40.
  fakta        dicatat 1 Okt 2026
    sepeda  jenis     Barang             berlaku 1 Jan 2026
    rangka  jenis     Barang             berlaku 1 Jan 2026
    roda    jenis     Barang             berlaku 1 Jan 2026
    pipa    jenis     Barang             berlaku 1 Jan 2026
    ban     jenis     Barang             berlaku 1 Jan 2026
    jari    jenis     Barang             berlaku 1 Jan 2026
    b1      jenis     BarisBOM           berlaku 1 Jan 2026
    b1      induk     sepeda             berlaku 1 Jan 2026
    b1      komponen  rangka             berlaku 1 Jan 2026
    b1      jumlah    1                  berlaku 1 Jan 2026
    b2      jenis     BarisBOM           berlaku 1 Jan 2026
    b2      induk     sepeda             berlaku 1 Jan 2026
    b2      komponen  roda               berlaku 1 Jan 2026
    b2      jumlah    2                  berlaku 1 Jan 2026
    b3      jenis     BarisBOM           berlaku 1 Jan 2026
    b3      induk     rangka             berlaku 1 Jan 2026
    b3      komponen  pipa               berlaku 1 Jan 2026
    b3      jumlah    4                  berlaku 1 Jan 2026
    b4      jenis     BarisBOM           berlaku 1 Jan 2026
    b4      induk     roda               berlaku 1 Jan 2026
    b4      komponen  ban                berlaku 1 Jan 2026
    b4      jumlah    1                  berlaku 1 Jan 2026
    b5      jenis     BarisBOM           berlaku 1 Jan 2026
    b5      induk     roda               berlaku 1 Jan 2026
    b5      komponen  jari               berlaku 1 Jan 2026
    b5      jumlah    32                 berlaku 1 Jan 2026
    po      jenis     PerintahProduksi   berlaku 1 Okt 2026
    po      produk    sepeda             berlaku 1 Okt 2026
    po      jumlah    10                 berlaku 1 Okt 2026
  tanya        po.kebutuhan_bahan(pipa)   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        40

contoh ban_untuk_sepuluh_sepeda
  macam        hitung
  nama         Ban untuk sepuluh sepeda
  penjelasan   Satu sepeda butuh 2 roda, masing-masing 1 ban: 2 × 10 = 20.
  fakta        sama dengan pipa_untuk_sepuluh_sepeda
  tanya        po.kebutuhan_bahan(ban)   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        20

contoh jari_untuk_sepuluh_sepeda
  macam        hitung
  nama         Jari-jari untuk sepuluh sepeda
  penjelasan   Satu sepeda butuh 2 × 32 = 64 jari-jari: 64 × 10 = 640.
  fakta        sama dengan pipa_untuk_sepuluh_sepeda
  tanya        po.kebutuhan_bahan(jari)   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        640

contoh susunan_berputar
  macam        hitung
  nama         Roda dicatat membutuhkan sepeda
  penjelasan   Sepeda → roda → sepeda. Hasilnya tidak dapat dihitung karena
               putaran, bukan macet.
  fakta        sama dengan pipa_untuk_sepuluh_sepeda
    b6      jenis     BarisBOM           berlaku 1 Jan 2026   dicatat 1 Okt 2026
    b6      induk     roda               berlaku 1 Jan 2026   dicatat 1 Okt 2026
    b6      komponen  sepeda             berlaku 1 Jan 2026   dicatat 1 Okt 2026
    b6      jumlah    1                  berlaku 1 Jan 2026   dicatat 1 Okt 2026
  tanya        po.kebutuhan_bahan(pipa)   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        tidak dapat dihitung: putaran
```

## M2. Biaya standar bertingkat

Modul ini memakai modul M1, menambah ongkos sendiri setiap barang, dan memakai
fakta susunan yang sama.

```uniti
modul kertas/m2@v1
  pakai kertas/m1@v1

sifat biaya_sendiri : angka (uang, posisi)

berlaku untuk Barang:
  biaya_sendiri

hitungan Barang.biaya_standar : angka (uang, posisi), tertutup:
  ini.biaya_sendiri
  + jumlah(semua(BarisBOM, b: b.induk = ini), b: b.jumlah × b.komponen.biaya_standar)

contoh biaya_roda
  macam        hitung
  nama         Biaya standar roda
  penjelasan   80.000 + 32 × 2.000 + 20.000 = 164.000.
  fakta        sama dengan pipa_untuk_sepuluh_sepeda
    pipa    biaya_sendiri  50.000 IDR    berlaku 1 Jan 2026   dicatat 1 Okt 2026
    ban     biaya_sendiri  80.000 IDR    berlaku 1 Jan 2026   dicatat 1 Okt 2026
    jari    biaya_sendiri  2.000 IDR     berlaku 1 Jan 2026   dicatat 1 Okt 2026
    roda    biaya_sendiri  20.000 IDR    berlaku 1 Jan 2026   dicatat 1 Okt 2026
    rangka  biaya_sendiri  100.000 IDR   berlaku 1 Jan 2026   dicatat 1 Okt 2026
    sepeda  biaya_sendiri  150.000 IDR   berlaku 1 Jan 2026   dicatat 1 Okt 2026
  tanya        roda.biaya_standar   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        164.000 IDR

contoh biaya_rangka
  macam        hitung
  nama         Biaya standar rangka
  penjelasan   4 × 50.000 + 100.000 = 300.000.
  fakta        sama dengan biaya_roda
  tanya        rangka.biaya_standar   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        300.000 IDR

contoh biaya_sepeda
  macam        hitung
  nama         Biaya standar sepeda
  penjelasan   300.000 + 2 × 164.000 + 150.000 = 778.000.
  fakta        sama dengan biaya_roda
  tanya        sepeda.biaya_standar   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        778.000 IDR
```
