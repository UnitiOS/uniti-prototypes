# 0013. Tujuh jenis nilai; uang dan ukuran sebagai angka bersatuan

Tanggal: 2026-10-17
Status: diterima

**Latar**
Setiap nilai harus punya arti yang sama bagi pembaca mana pun. Daftar jenis
nilai adalah bentuk, jadi harus tertutup, kecil, dan tidak perlu bertambah
ketika domain baru datang.

**Keputusan**
- Tujuh jenis nilai: **teks, angka, ya/tidak, tanggal, saat, pilihan,
  rujukan**.
- Uang, berat, panjang, dan lama waktu **bukan** jenis nilai sendiri, melainkan
  **angka bersatuan**.
- Angka selalu **pasti** (desimal). Pembulatan adalah aturan hitung.
- Teks **boleh** membawa kode bahasa (BCP 47); label **wajib** membawanya.

**Alternatif**
- *Jenis nilai khusus untuk uang, persen, lama waktu, dan sebagainya.*
  Ditolak: daftar akan terus bertambah setiap kali ada ukuran baru, dan setiap
  jenis baru butuh aturannya sendiri.
- *Angka perkiraan (bilangan biner).* Ditolak: hasil hitungan uang bisa
  meleset sedikit, dan dua pembaca bisa mendapat angka yang berbeda.
- *Kode bahasa wajib untuk semua teks.* Ditolak: nama orang dan kode tidak
  punya bahasa.

**Akibat**
- Daftar besaran dan satuan dimuat di `isi/daftar-kode` (tahap 6).
