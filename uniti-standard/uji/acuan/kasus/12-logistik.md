# Logistik

Kasus X1 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md) §4.L),
ditulis dalam notasi acuan dengan inti dan pustaka hitung.

## X1. Ongkos kirim dengan berat volumetrik

Satuan ikut dihitung: cm × cm × cm ÷ (cm³/kg) = kg.

```uniti
modul kertas/x1@v1
  pakai uniti/hitung@v0

konsep Layanan
konsep Paket

sifat tarif_per_kg : angka (uang/massa, posisi)
sifat layanan : rujukan Layanan
sifat berat : angka (massa, posisi)
sifat panjang : angka (panjang, posisi)
sifat lebar : angka (panjang, posisi)
sifat tinggi : angka (panjang, posisi)

berlaku untuk Layanan:
  tarif_per_kg wajib

berlaku untuk Paket:
  layanan      wajib
  berat        wajib
  panjang      wajib
  lebar        wajib
  tinggi       wajib

hitungan Paket.ongkir : angka (uang, bertambah), tertutup:
  misalkan volumetrik = ini.panjang × ini.lebar × ini.tinggi ÷ 5.000 cm³/kg
  bulatkan(terbesar(ini.berat, volumetrik), 0,5 kg, ke_atas) × ini.layanan.tarif_per_kg

contoh berat_volumetrik
  macam        hitung
  nama         Berat volumetrik lebih besar
  penjelasan   Berat 2,3 kg, ukuran 40 × 30 × 20 cm. Volumetrik 24.000 cm³ ÷
               5.000 = 4,8 kg, dibulatkan ke atas menjadi 5 kg.
               5 × 9.000 = 45.000.
  zona         WIB
  fakta        dicatat 6 Okt 2026 09.00
    reguler  jenis         Layanan         berlaku 1 Jan 2026
    reguler  tarif_per_kg  9.000 IDR/kg    berlaku 1 Jan 2026
    k1       jenis         Paket           berlaku 6 Okt 2026
    k1       layanan       reguler         berlaku 6 Okt 2026
    k1       berat         2,3 kg          berlaku 6 Okt 2026
    k1       panjang       40 cm           berlaku 6 Okt 2026
    k1       lebar         30 cm           berlaku 6 Okt 2026
    k1       tinggi        20 cm           berlaku 6 Okt 2026
  tanya        k1.ongkir   T: 6 Okt 2026   D: 6 Okt 2026 12.00
  hasil        45.000 IDR
```
