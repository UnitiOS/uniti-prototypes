# 0031. Hitungan terbuka dan sumbangan

Tanggal: 2026-10-19
Status: diterima

**Latar**
Satu angka sering dibentuk oleh modul dari pembuat yang berbeda. Stok barang
bertambah oleh modul pembelian, berkurang oleh modul penjualan, dan berkurang
selama disewa oleh modul penyewaan milik Rudi. Pemilik hitungan di kamus tidak
mungkin mengenal semua modul itu.

**Keputusan**
- Pemilik sifat hitungan menyatakan hitungannya **terbuka** atau
  **tertutup**, seperti daftar pilihan.
- Pada hitungan terbuka, siapa pun boleh menambah **sumbangan** di modulnya
  sendiri, dengan alamatnya sendiri.
- Sumbangan wajib menghasilkan jenis nilai, besaran, dan arah yang sama dengan
  hitungannya.
- Aturan pemilik menyatakan cara sumbangan digabung, dengan cara yang tidak
  bergantung pada urutan: jumlah, terkecil, terbesar, semua benar, atau ada
  yang.
- Sumbangan hanya berlaku bagi organisasi yang memasang modul penyumbangnya.
- Hitungan yang tertutup boleh dibuka di versi berikutnya. Hitungan yang
  terbuka tidak boleh ditutup.

**Alternatif**
- *Tidak boleh ada sumbangan; pemilik harus mengenal semua sumbernya.*
  Ditolak: kamus tidak bisa mengenal modul yang dibuat sesudahnya.
- *Pihak lain boleh mengganti seluruh aturan.* Ditolak: satu organisasi akan
  punya dua arti stok, dan pemilik kehilangan kendali atas hitungannya.

**Akibat**
- Pola yang sama dengan sifat tambahan dan daftar terbuka: menambah tanpa
  meminta izin dan tanpa mengubah milik orang lain.
- Satu kejadian yang dicatat di dua modul tetap terhitung dua kali. Itu
  masalah data, dan tidak bisa dicegah bentuk.
