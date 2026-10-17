# 0003. Standar sendiri, dengan tiga cara berhubungan dengan standar luar

Tanggal: 2026-10-17
Status: diterima

**Latar**
Banyak standar luar yang sudah mapan, tetapi masing-masing hanya menguasai
satu bidang sempit: mata uang, satuan, asal-usul data, deskripsi di web, atau
model ekonomi. Uniti membutuhkan sesuatu yang rinci dan sekaligus sangat
luas, ditambah hal-hal yang belum dimiliki standar mana pun. Pertanyaannya:
apakah Uniti "mengikuti" standar luar, atau membuat standarnya sendiri?

**Keputusan**
Uniti membuat **standarnya sendiri**, terinspirasi dari standar luar, dan
berhubungan dengan standar luar dengan tiga cara:

| Jenis | Sikap |
|---|---|
| Daftar kode yang sudah baku (mata uang, satuan, negara, bahasa) | Dipakai langsung, tidak dibuat ulang |
| Konsep yang punya padanan di standar luar | Milik Uniti, dengan jembatan ke padanannya |
| Hal yang belum ada standarnya | Milik Uniti sepenuhnya |

Dengan cara ini, orang luar mengenali daftar kode secara langsung, memahami
konsep lewat jembatannya, dan hanya perlu mempelajari dari awal hal-hal yang
memang khas Uniti.

**Alternatif**
- *Mengikuti satu standar luar sepenuhnya.* Ditolak: tidak ada satu standar
  yang mencakup seluruh kebutuhan, dan isinya tidak dirancang untuk mencatat
  kegiatan organisasi dari waktu ke waktu.
- *Membuat semuanya sendiri tanpa jembatan.* Ditolak: Uniti akan menjadi
  "satu lagi standar" yang sulit dipahami dan sulit dihubungkan dengan sistem
  lain.

**Akibat**
- Bentuk konsep menyediakan tempat untuk jembatan, dan bentuk hubungan
  memuat jenis hubungan "sama atau mirip artinya dengan".
- Bagian B memuat daftar kode luar yang dipakai.
- Pola ini serupa dengan standar kesehatan FHIR, yang membuat konsepnya
  sendiri tetapi memakai daftar kode yang sudah ada dan menyebut padanannya di
  standar lain.
