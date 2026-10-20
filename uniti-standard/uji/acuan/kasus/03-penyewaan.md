# Penyewaan

Kasus S1 sampai S4 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.C), ditulis dalam notasi acuan. S1, S2, dan S3 juga ada di
[`00-contoh-bentuk.md`](00-contoh-bentuk.md) dengan modul dari lampiran A; di
sini ditulis lagi persis menurut uji kertas.

## S1. Total bayar

```uniti
modul kertas/s1@v1

konsep Barang
konsep Sewa

sifat barang : rujukan Barang
sifat tarif_harian : angka (uang/lama_waktu, posisi)
sifat mulai : tanggal
sifat selesai : tanggal

berlaku untuk Barang:
  tarif_harian

berlaku untuk Sewa:
  barang       wajib
  mulai        wajib
  selesai      wajib

bantu Sewa.masa : rentang:
  rentang(ini.mulai, ini.selesai)

hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup:
  ini.barang.tarif_harian × lama(ini.masa, hari)

contoh tiga_malam
  macam        hitung
  nama         Sewa tiga malam
  penjelasan   Tarif 50.000 sehari, sewa 6 sampai 9 Oktober: 6, 7, dan 8
               Oktober, jadi 150.000.
  zona         WIB
  fakta        dicatat 5 Okt 2026 10.00
    tenda  jenis         Barang           berlaku 1 Okt 2026
    tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    r1     jenis         Sewa             berlaku 5 Okt 2026
    r1     barang        tenda            berlaku 5 Okt 2026
    r1     mulai         6 Okt 2026       berlaku 5 Okt 2026
    r1     selesai       9 Okt 2026       berlaku 5 Okt 2026
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 6 Okt 2026
  hasil        150.000 IDR
```

## S2. Tarif berubah di tengah masa sewa

Kebijakan B memakai `irisan` seperti di uji kertas. Hasilnya sama dengan
`lama(r.rentang, hari)` di 06 §4, karena `riwayat` sudah memotong rentangnya
ke masa sewa.

```uniti
modul kertas/s2@v1
  pakai kertas/s1@v1

hitungan Sewa.total_bayar_a : angka (uang, bertambah), tertutup:
  pada(ini.masa.mulai, ini.barang.tarif_harian) × lama(ini.masa, hari)

hitungan Sewa.total_bayar_b : angka (uang, bertambah), tertutup:
  jumlah(riwayat(ini.barang.tarif_harian, dalam: ini.masa),
         r: r.nilai × lama(irisan(r.rentang, ini.masa), hari))

contoh tarif_hari_mulai
  macam        hitung
  nama         Kebijakan A: tarif pada hari mulai
  penjelasan   Tarif 50.000, diganti 60.000 sejak 1 November. Sewa
               29 Oktober sampai 3 November, lima hari, dengan tarif hari
               pertama: 5 × 50.000 = 250.000.
  zona         WIB
  fakta        dicatat 20 Okt 2026 09.00
    tenda      jenis         Barang           berlaku 1 Okt 2026
    f1: tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    f2: tenda  tarif_harian  60.000 IDR/hari  berlaku 1 Nov 2026   mengganti f1
    r1         jenis         Sewa             berlaku 20 Okt 2026
    r1         barang        tenda            berlaku 20 Okt 2026
    r1         mulai         29 Okt 2026      berlaku 20 Okt 2026
    r1         selesai       3 Nov 2026       berlaku 20 Okt 2026
  tanya        r1.total_bayar_a   T: 29 Okt 2026   D: 29 Okt 2026
  hasil        250.000 IDR

contoh tarif_setiap_hari
  macam        hitung
  nama         Kebijakan B: tarif yang berlaku setiap hari
  penjelasan   Tiga hari di Oktober dan dua hari di November:
               3 × 50.000 + 2 × 60.000 = 270.000.
  zona         WIB
  fakta        sama dengan tarif_hari_mulai
  tanya        r1.total_bayar_b   T: 29 Okt 2026   D: 29 Okt 2026
  hasil        270.000 IDR
```

## S3. Barang yang sama tidak bisa disewa bersamaan

```uniti
modul kertas/s3@v1
  pakai kertas/s1@v1

syarat Sewa.tidak_bentrok
  label.id     Tidak bentrok
  arti.id      Satu barang tidak disewakan dua kali pada hari yang sama.
  pesan.id     Barang ini sudah disewa pada sebagian masa itu.
  aturan:
    banyaknya(semua(Sewa, s: s ≠ ini dan s.barang = ini.barang
                            dan ada(irisan(s.masa, ini.masa)))) = 0

contoh beririsan_12_okt
  macam        tolak
  nama         Sewa 12 sampai 14 Oktober bentrok
  penjelasan   Tenda sudah disewa 10 sampai 13 Oktober. Sewa baru beririsan
               pada 12 Oktober.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    tenda  jenis    Barang        berlaku 1 Okt 2026
    r1     jenis    Sewa          berlaku 1 Okt 2026
    r1     barang   tenda         berlaku 1 Okt 2026
    r1     mulai    10 Okt 2026   berlaku 1 Okt 2026
    r1     selesai  13 Okt 2026   berlaku 1 Okt 2026
  aksi         dicatat 5 Okt 2026 15.00
    r2     jenis    Sewa          berlaku 5 Okt 2026
    r2     barang   tenda         berlaku 5 Okt 2026
    r2     mulai    12 Okt 2026   berlaku 5 Okt 2026
    r2     selesai  14 Okt 2026   berlaku 5 Okt 2026
  hasil        ditolak oleh tidak_bentrok, hal r2

contoh bersambung_13_okt
  macam        terima
  nama         Sewa 13 sampai 15 Oktober tidak bentrok
  penjelasan   Rentang setengah terbuka: sewa pertama berakhir sebelum
               13 Oktober, jadi tidak ada hari yang dipakai dua sewa.
  zona         WIB
  fakta        sama dengan beririsan_12_okt
  aksi         dicatat 5 Okt 2026 15.00
    r2     jenis    Sewa          berlaku 5 Okt 2026
    r2     barang   tenda         berlaku 5 Okt 2026
    r2     mulai    13 Okt 2026   berlaku 5 Okt 2026
    r2     selesai  15 Okt 2026   berlaku 5 Okt 2026
  hasil        diterima
```

## S4. Denda keterlambatan bertingkat

Di uji kertas, `selisih` dibandingkan dengan 3 dan dikali 10.000 tanpa satuan.
`selisih` menghasilkan lama waktu, jadi di sini dibagi `1 hari` dulu, dan denda
bersatuan IDR (06 §2.8).

```uniti
modul kertas/s4@v1

konsep Sewa

sifat janji_kembali : tanggal
sifat kembali : tanggal

berlaku untuk Sewa:
  janji_kembali  wajib
  kembali

hitungan Sewa.denda : angka (uang, bertambah), tertutup:
  misalkan telat = terbesar(0, selisih(ini.janji_kembali, ini.kembali, hari) ÷ 1 hari)
  terkecil(150.000 IDR,
           terkecil(telat, 3) × 10.000 IDR + terbesar(telat − 3, 0) × 20.000 IDR)

contoh telat_enam_hari
  macam        hitung
  nama         Telat enam hari
  penjelasan   3 × 10.000 + 3 × 20.000 = 90.000.
  zona         WIB
  fakta        dicatat 16 Okt 2026 17.00
    r1   jenis          Sewa          berlaku 1 Okt 2026
    r1   janji_kembali  10 Okt 2026   berlaku 1 Okt 2026
    r1   kembali        16 Okt 2026   berlaku 16 Okt 2026
  tanya        r1.denda   T: 16 Okt 2026   D: 16 Okt 2026 18.00
  hasil        90.000 IDR

contoh telat_dua_belas_hari
  macam        hitung
  nama         Telat dua belas hari, dibatasi
  penjelasan   3 × 10.000 + 9 × 20.000 = 210.000, dibatasi menjadi 150.000.
  zona         WIB
  fakta        dicatat 22 Okt 2026 17.00
    r1   jenis          Sewa          berlaku 1 Okt 2026
    r1   janji_kembali  10 Okt 2026   berlaku 1 Okt 2026
    r1   kembali        22 Okt 2026   berlaku 22 Okt 2026
  tanya        r1.denda   T: 22 Okt 2026   D: 22 Okt 2026 18.00
  hasil        150.000 IDR
```
