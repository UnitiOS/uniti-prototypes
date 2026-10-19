# 0038. Contoh sebagai kontrak antarversi dan antarmodul

Tanggal: 2026-10-19
Status: diterima

**Latar**
Jenis perubahan antarversi (keputusan 0012) menunjukkan apa yang berubah,
tetapi tidak menunjukkan akibatnya pada angka. Pemakai sebuah modul perlu
tahu, sebelum memasang versi baru, apakah angkanya akan berubah.

**Keputusan**
- Contoh dari versi lama dijalankan lagi dengan versi baru. Yang gagal wajib
  diperbaiki, atau ditandai **diganti** dengan alasan.
- Contoh tidak pernah dihapus. Contoh yang diganti tetap terbaca dan tidak
  dijalankan lagi.
- Setiap contoh yang diganti karena gagal dilaporkan mesin sebagai **perilaku
  berubah**, dengan hasil lama, hasil baru, dan alasannya.
- Sebelum sebuah modul memakai versi baru dari modul lain, semua contohnya
  dijalankan dengan versi baru itu.
- Organisasi boleh menulis contoh di modulnya sendiri untuk mengikat susunan
  modul yang dipasangnya.

**Alternatif**
- *Pembuat menyatakan sendiri apakah perilaku berubah.* Ditolak, dengan alasan
  yang sama seperti di keputusan 0012.
- *Contoh lama yang gagal menghalangi versi baru selamanya.* Ditolak:
  kebijakan yang sah boleh berubah, asalkan perubahannya terlihat.

**Akibat**
- Penandaan contoh diganti di kamus mungkin perlu persetujuan lebih dari satu
  pihak. Dibahas bersama tata kelola (kajian A2).
