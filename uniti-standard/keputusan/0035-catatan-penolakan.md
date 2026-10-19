# 0035. Catatan penolakan

Tanggal: 2026-10-19
Status: diterima

**Latar**
Aksi yang ditolak tidak mencatat fakta apa pun. Tetapi pemilik usaha, pemeriksa,
dan AI perlu tahu apa yang pernah dicoba dan kenapa ditolak.

**Keputusan**
- Setiap aksi yang ditolak, oleh syarat maupun oleh aturan bentuk, dicatat
  sebagai **catatan penolakan**: aksi yang dicoba beserta fakta-faktanya,
  pelaku dan penyetujunya, kapan dicoba, dan setiap penolakannya.
- Catatan penolakan bukan fakta. Ia tidak pernah ikut terbaca ketika fakta
  dibaca dan tidak pernah memengaruhi hasil hitungan, tetapi bisa dibaca
  kembali.

**Alternatif**
- *Tidak dicatat.* Ditolak: penolakan tidak bisa diperiksa, dan pemilik usaha
  tidak tahu kenapa transaksinya ditolak.
- *Dicatat sebagai fakta.* Ditolak: aksi yang ditolak tidak pernah terjadi,
  dan akan tercampur dengan pembacaan fakta.

**Akibat**
- Catatan penolakan bisa memuat data pribadi dari aksi yang dicoba. Masa
  simpannya masih menjadi pertanyaan terbuka, bersama kajian D2.
