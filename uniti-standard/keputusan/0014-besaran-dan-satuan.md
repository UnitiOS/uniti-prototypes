# 0014. Besaran di sifat, satuan di nilai

Tanggal: 2026-10-17
Status: diterima

**Latar**
Sebuah harga bisa dalam rupiah atau dolar, sebuah berat dalam kilogram atau
gram. Perlu ditentukan di mana satuan ditulis: sekali di sifatnya, atau di
setiap nilai.

**Keputusan**
- Sifat angka **boleh menetapkan satu besaran** (uang, massa, lama waktu, …).
- Bila besaran ditetapkan, **setiap nilai wajib membawa satuan** dari besaran
  itu, misalnya `150.000 IDR` atau `10 USD`.
- Besaran dan satuan diambil dari daftar kode baku: ISO 4217 untuk mata uang,
  UCUM untuk satuan lain.
- **Tidak ada konversi otomatis.** Konversi adalah aturan hitung; kurs dicatat
  sebagai fakta.

**Alternatif**
- *Satuan tetap per sifat* ("harga selalu dalam rupiah"). Ditolak: organisasi
  dengan dua mata uang harus membuat dua sifat untuk arti yang sama, dan kamus
  tidak bisa dipakai lintas negara.
- *Satuan bebas di setiap nilai tanpa besaran di sifat.* Ditolak: mesin tidak
  bisa menolak nilai yang tidak masuk akal, seperti "harga = 5 kg".

**Akibat**
- Laporan lintas mata uang selalu menyebut kurs yang dipakainya, karena kurs
  adalah fakta dengan asal-usul.
