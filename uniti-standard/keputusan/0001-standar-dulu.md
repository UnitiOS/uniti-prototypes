# 0001. Standar dulu, perangkat lunak mengikuti

Tanggal: 2026-10-17
Status: sebagian diganti oleh 0052. Hasil perbandingan dengan sistem adalah
sistem baru yang dibangun dari standar, bukan daftar perubahan untuk prototipe.

**Latar**
Selama prototipe, kosakata dasar Uniti (peran-peran di "core") dirancang
bersamaan dengan perangkat lunaknya, dan bentuknya banyak ditentukan oleh apa
yang bisa dikerjakan kode saat itu. Beberapa bagian tidak pernah terpakai dan
harus dibongkar. Uniti ingin menjadi standar yang bisa diikuti siapa pun, dan
itu tidak mungkin bila standarnya hanya ada di dalam satu perangkat lunak.

**Keputusan**
- Standar Uniti ditulis sebagai dokumen tersendiri, tanpa merujuk perangkat
  lunak, database, atau kode yang sudah ada.
- Bila perangkat lunak berbeda dengan standar, yang benar adalah standar.
- Pengalaman dari prototipe dipakai sebagai inspirasi, bukan sebagai patokan.
- Perbandingan dengan sistem yang ada dilakukan **setelah** v0.1 dibekukan,
  dan hasilnya adalah daftar perubahan untuk sistem.

**Alternatif**
- *Merumuskan standar dari apa yang sudah ada di kode.* Ditolak: standarnya
  akan mewarisi batasan kode saat ini, dan hal yang belum dibangun tidak akan
  pernah masuk.
- *Menulis standar dan kode bersamaan.* Ditolak: pengalaman prototipe
  menunjukkan kode cenderung menentukan bentuk.

**Akibat**
- Pekerjaan perangkat lunak yang bergantung pada bentuk dasar, termasuk
  pembaruan "core", ditunda sampai v0.1 selesai.
- Implementasi Uniti sendiri kelak hanyalah salah satu pelaksana standar.
