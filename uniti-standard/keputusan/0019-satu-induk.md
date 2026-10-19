# 0019. Satu induk

Tanggal: 2026-10-17
Status: diterima

**Latar**
Konsep boleh menjadi turunan konsep lain ("Sewa adalah jenis dari
Transaksi"). Perlu ditentukan apakah sebuah konsep boleh punya lebih dari satu
induk.

**Keputusan**
- Sebuah konsep punya **paling banyak satu induk**.
- Turunan mewarisi semua sifat induknya, termasuk yang wajib.
- Kebutuhan "termasuk dua golongan" dipenuhi dengan menambah sifat ke konsep
  (keputusan 0017) dan dengan memisahkan jenis dari peran (keputusan 0018).

**Alternatif**
- *Banyak induk.* Ditolak untuk sekarang: arti dan sifat wajib yang diwarisi
  dari dua arah mudah membingungkan.

**Akibat**
- Bila kelak terbukti perlu, aturan ini bisa dilonggarkan menjadi banyak induk
  di versi standar berikutnya tanpa merusak isi yang ada. Arah sebaliknya akan
  merusak, karena itu yang dipilih adalah yang lebih ketat.
