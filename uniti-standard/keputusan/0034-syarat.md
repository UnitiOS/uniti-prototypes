# 0034. Syarat: aturan ya/tidak yang diperiksa per aksi

Tanggal: 2026-10-19
Status: diterima

**Latar**
Organisasi punya aturan bisnis yang menyangkut hasil hitungan: stok tidak
boleh negatif, barang yang sedang disewa tidak bisa disewakan lagi, pembelian
besar perlu disetujui manajer. Sifat wajib (keputusan 0020) tidak cukup untuk
menuliskannya.

**Keputusan**
- **Syarat** adalah aturan hitung yang hasilnya ya atau tidak, ditulis untuk
  satu konsep, dengan kartu yang memuat pesan penolakan.
- Siapa pun boleh menulis syarat di modulnya sendiri, untuk konsep milik
  siapa pun. Syarat hanya berlaku bagi organisasi yang memasang modul itu.
- Syarat diperiksa per aksi, untuk setiap hal yang hasilnya bisa berubah
  karena aksi itu.
- Aksi ditolak seluruhnya bila ada syarat yang sesudah aksi bernilai tidak,
  padahal sebelumnya bernilai ya atau belum ada. Pelanggaran yang sudah ada
  sebelum aksi tidak menghalangi aksi, tetapi dilaporkan.
- Hanya syarat yang boleh membaca keadaan sebelum aksi (`sebelum`) dan
  asal-usul aksi (`aksi_ini.pelaku`, `aksi_ini.penyetuju`).
- Setiap penolakan menyebut syarat dan alamatnya, modul asalnya dengan versi
  persis, hal dan waktu berlaku tempat syarat gagal, dan pesan penolakannya.

**Alternatif**
- *Syarat hanya boleh ditulis pemilik konsep.* Ditolak: Rudi butuh aturan
  bisnisnya sendiri atas konsep kamus.
- *Setiap syarat harus terpenuhi untuk semua hal setelah setiap aksi.*
  Ditolak: memasang syarat baru di atas data lama akan mengunci semua aksi.
- *Izin dan perpindahan status sebagai mesin tersendiri*, seperti di PoC.
  Ditolak: keduanya cukup ditulis sebagai syarat yang membaca aksi
  (`uji/01-hitung.md`, O2 dan O3).

**Akibat**
- Cara memeriksa syarat setelah koreksi yang waktu berlakunya jauh di masa
  lalu masih perlu diuji dengan penghitung acuan.
