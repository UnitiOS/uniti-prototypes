# 0011. Alamat tanpa versi; identitas hal acak

Tanggal: 2026-10-17
Status: diterima

**Latar**
Fakta disimpan bertahun-tahun, sementara isi terus berganti versi dan kode
buatan manusia bisa berubah.

**Keputusan**
- **Alamat isi tidak memuat versi.** Konsep dan sifat beralamat sama di semua
  versi modulnya. Versi yang dipakai dicatat di setiap fakta (versi acuan).
  Bila arti berubah secara mendasar, dibuat alamat baru.
- **Identitas sebuah hal acak**, unik di seluruh dunia, permanen, dan tidak
  bermakna. Kode yang bermakna bagi manusia (nomor pelanggan, kode barang,
  nomor induk) dicatat sebagai sifat.
- Hal yang sama di dua organisasi punya dua identitas, yang bisa dihubungkan
  dengan fakta "sama dengan". Bentuknya belum ditentukan.

**Alternatif**
- *Versi di dalam alamat.* Ditolak: setiap versi baru akan memutus fakta lama
  dari isinya.
- *Kode bermakna sebagai identitas.* Ditolak: kode berubah, salah ketik, atau
  dipakai ulang, sedangkan identitas tidak boleh.

**Akibat**
- Mengganti nama untuk manusia dilakukan lewat label, bukan alamat.
