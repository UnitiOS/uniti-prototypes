# 0040. Uji kesesuaian untuk implementasi

Tanggal: 2026-10-19
Status: diterima

**Latar**
Perangkat lunak mana pun boleh melaksanakan standar (prinsip P11). Perlu ada
cara yang sama bagi semua orang untuk membuktikan bahwa sebuah implementasi
memang mengikutinya.

**Keputusan**
- Standar memuat **uji kesesuaian**: kumpulan contoh milik standar, dalam
  bentuk yang sama dengan contoh di modul, beralamat di bawah pemilik
  `standar`.
- Uji kesesuaian dikelompokkan menurut bagian bentuk dan menurut tingkat
  operasi hitung.
- Implementasi menyatakan tingkat yang didukungnya, dan boleh menyatakan
  mengikuti standar hanya bila lulus uji untuk tingkat itu dan semua kelompok
  di luar hitungan. Pernyataan itu selalu menyebut versi standar dan
  tingkatnya.
- Implementasi menolak memasang modul yang memuat aturan di atas tingkatnya.

**Alternatif**
- *Kesesuaian dinyatakan sendiri tanpa uji.* Ditolak: tidak bisa diperiksa.
- *Satu uji untuk semua tingkat.* Ditolak, sesuai keputusan 0026.

**Akibat**
- Penghitung acuan menjadi implementasi pertama yang harus lulus uji ini.
- Siapa yang boleh memakai nama Uniti untuk pernyataan kesesuaian dibahas di
  kajian B7.
