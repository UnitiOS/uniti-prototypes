# 0006. Enam ragam fakta, diturunkan dari dua pertanyaan

Tanggal: 2026-10-17
Status: diterima

**Latar**
Fakta baru bisa menyentuh fakta lama dengan berbagai cara. Daftar yang disusun
dari contoh ("salah ketik", "harga naik", …) mudah bocor, karena selalu ada
kasus yang belum terpikirkan. Daftarnya harus lengkap dan tahan lama.

**Keputusan**
- Ragam fakta diturunkan dari dua pertanyaan tentang fakta lama yang disentuh:
  *apakah dulu benar?* dan *apakah ada nilai penggantinya?* Dua pertanyaan ini
  menghasilkan tepat empat ragam: **penggantian**, **pengakhiran**,
  **koreksi**, dan **penarikan**.
- Ditambah **pernyataan** untuk fakta yang tidak menyentuh fakta lain, dan
  **penghitaman** **[sementara]** untuk nilai yang tidak boleh dibaca lagi
  (keputusan 0009).
- Ragam adalah bentuk dengan daftar tertutup. **Alasan** sebuah perubahan
  adalah isi dengan daftar terbuka.

**Alternatif**
- *Tiga ragam: perubahan dunia, koreksi, penarikan.* Ditolak: tidak bisa
  menyatakan sesuatu yang berakhir tanpa pengganti, misalnya keanggotaan yang
  berhenti.
- *Daftar ragam dari contoh-contoh nyata.* Ditolak: tidak pernah bisa dipastikan
  lengkap.

**Akibat**
- Setiap ragam selain pernyataan menyebut fakta sasarannya.
- Alasan-alasan perubahan disediakan di kamus dan bisa terus bertambah.
