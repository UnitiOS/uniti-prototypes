# 0016. Daftar pilihan terbuka atau tertutup

Tanggal: 2026-10-17
Status: diterima

**Latar**
Daftar pilihan seperti "cara bayar" dibuat oleh satu pemilik, tetapi
organisasi lain sering butuh pilihan yang belum ada, misalnya QRIS atau BPJS.

**Keputusan**
- Daftar pilihan punya **alamat sendiri**, sehingga satu daftar bisa dipakai
  banyak sifat.
- Pemilik menyatakan daftarnya **terbuka** atau **tertutup**.
- Ke daftar terbuka, siapa pun boleh menambah pilihan **di modulnya sendiri**.
  Alamat pilihan itu memuat penambahnya, jadi tidak bertabrakan. Pilihan
  tambahan hanya berlaku bagi organisasi yang memasang modulnya.
- Daftar tertutup boleh dibuka kemudian; daftar terbuka tidak boleh ditutup.
- Daftar kode baku (mata uang, negara, bahasa) selalu tertutup.

**Alternatif**
- *Semua daftar tertutup.* Ditolak: setiap kebutuhan baru harus menunggu
  pemilik daftar, atau memaksa orang membuat daftar tiruan.
- *Semua daftar terbuka.* Ditolak: daftar seperti mata uang memang tidak boleh
  ditambah sembarangan.

**Akibat**
- `02-alamat.md` menambah daftar pilihan sebagai isi yang diberi alamat.
- Hubungan "masuk daftar" ditambahkan ke daftar hubungan (keputusan 0023).
