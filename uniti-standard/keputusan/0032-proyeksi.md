# 0032. Proyeksi: hasil hitungan yang disimpan

Tanggal: 2026-10-19
Status: diterima

**Latar**
Keputusan 0008 mengizinkan hasil hitungan disimpan untuk mempercepat
pembacaan, tanpa menjadi sumber kebenaran. Bentuknya perlu dirinci.

**Keputusan**
- **Proyeksi** adalah hasil hitungan yang disimpan. Ia menyebut sifat
  hitungan, hal, parameter, T, D, susunan modul yang dipakai, dan fakta
  terakhir yang sudah diperhitungkan.
- Proyeksi boleh dibuang dan dibangun ulang kapan saja.
- Bila proyeksi berbeda dengan hitungan ulang dari fakta, yang benar adalah
  hitungan dari fakta.
- Pembaca harus bisa tahu apakah hasil yang dilihatnya mutakhir.
- Cara menyimpan dan kapan memperbarui diserahkan ke implementasi.
- Proyeksi untuk D yang sudah lewat tidak pernah usang. Pengecualiannya
  penghitaman [sementara]: proyeksi yang memakai nilai yang kemudian
  dihitamkan wajib dibuang.

**Alternatif**
- *Proyeksi dicatat sebagai fakta.* Ditolak oleh keputusan 0008.
- *Proyeksi tanpa keterangan kapan dihitung.* Ditolak: pembaca tidak bisa
  tahu bahwa angka yang dilihatnya sudah tertinggal.

**Akibat**
- Karena daftar operasi tertutup, mesin tahu macam setiap ringkasan dan bisa
  memilih cara memperbarui proyeksi yang paling hemat.
