# 0027. Setiap angka menyatakan arahnya

Tanggal: 2026-10-19
Status: diterima

**Latar**
Dalam percobaan sebelumnya, angka yang salah tanpa terlihat paling sering
berasal dari arti tanda yang tidak pernah ditulis: jumlah barang keluar yang
dicatat positif lalu ikut dijumlahkan sebagai tambahan, atau saldo yang
dijumlahkan seperti mutasi.

**Keputusan**
- Setiap sifat angka **wajib** menyatakan satu arah:
  - **bertambah**: perubahan; positif berarti sesudahnya ada lebih banyak;
  - **berkurang**: perubahan; positif berarti sesudahnya ada lebih sedikit;
  - **tanpa arah**: perubahan yang tidak pernah negatif; arahnya dinyatakan
    oleh sifat lain dari hal yang sama;
  - **posisi**: bukan perubahan, melainkan berapa banyak pada satu saat.
- Mengganti arah mengubah arti, sehingga wajib alamat baru.
- Aturan hitung yang mencampur arah dengan cara yang tidak masuk akal
  dilaporkan mesin (dirinci di `06-aturan-hitung`).

**Alternatif**
- *Arah tidak dinyatakan; pembaca menebak dari nama sifat.* Ditolak: itulah
  sumber kesalahan yang ditemukan.
- *Arah hanya disarankan.* Ditolak: angka yang paling berbahaya justru angka
  yang pembuatnya tidak merasa perlu menjelaskan.

**Akibat**
- Kartu sifat angka bertambah satu bagian wajib.
- Arah keempat semula disebut "tingkat". Namanya diganti menjadi "posisi"
  supaya tidak tertukar dengan tingkat operasi hitung (keputusan 0026).
