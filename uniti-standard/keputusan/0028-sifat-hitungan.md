# 0028. Sifat hitungan dibaca seperti sifat

Tanggal: 2026-10-19
Status: diterima

**Latar**
Angka yang diturunkan dari fakta, seperti total bayar atau stok, perlu dibaca
oleh manusia, AI, dan aturan lain. Perlu ditentukan bentuk aturan hitung dan
cara hasilnya dibaca.

**Keputusan**
- Setiap aturan hitung punya alamat, dan berupa salah satu dari: **sifat
  hitungan**, **bantu**, **syarat**, atau **sumbangan**.
- Sifat hitungan memakai kartu sifat yang sama, ditambah aturan, parameter
  bila ada, dan pernyataan terbuka atau tertutup. Ia berlaku untuk tepat satu
  konsep, beserta turunannya.
- Sifat hitungan dibaca dengan cara yang sama seperti sifat yang dicatat, pada
  (T, D). Nilainya tidak pernah boleh dicatat sebagai fakta.
- Bantu adalah hasil antara. Ia boleh berupa nilai antara (kumpulan, rekaman,
  rentang), hanya dipakai oleh aturan, dan tidak dibaca sebagai sifat.

**Alternatif**
- *Aturan berdiri sendiri, dan hasilnya hanya muncul di laporan.* Ditolak:
  data dan hasil hitungan dibaca dengan dua cara yang berbeda, dan hitungan di
  atas hitungan memerlukan mekanisme sendiri.
- *Satu sifat hitungan dengan aturan berbeda untuk konsep yang berbeda.*
  Ditolak untuk sekarang: satu alamat bisa diam-diam punya beberapa arti.
  Aturan khusus untuk konsep turunan menjadi pertanyaan terbuka.

**Akibat**
- Hitungan di atas hitungan berlaku dengan sendirinya.
- Kartu sifat untuk sifat hitungan memuat bagian yang sama dengan sifat lain,
  termasuk arah dan tanda data pribadi.
