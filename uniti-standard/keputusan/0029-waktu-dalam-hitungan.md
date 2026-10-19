# 0029. Waktu dalam hitungan: dua waktu, tanpa "sekarang", rentang setengah terbuka

Tanggal: 2026-10-19
Status: diterima

**Latar**
Fakta dibaca pada dua waktu (`bentuk/01-fakta.md` §2.5). Hasil hitungan harus
bisa dibaca kembali dengan cara yang sama, dan harus sama di implementasi mana
pun.

**Keputusan**
- Hasil sifat hitungan selalu ditanyakan pada (T, D). Setiap sifat di dalam
  aturan dibaca pada T menurut fakta yang diketahui per D.
- D tidak pernah berganti di dalam aturan. T boleh diganti untuk sebagian
  ungkapan dengan `pada`, dan nilai sepanjang sebuah rentang dibaca dengan
  `riwayat`.
- Aturan tidak bisa membaca "sekarang". Bila yang ditanyakan adalah keadaan
  hari ini, penanyanya memberikan T = hari ini. Aturan boleh memakai T sebagai
  nilai.
- Aturan boleh menerima periode sebagai parameter.
- Rentang selalu **setengah terbuka**: dari awalnya sampai sebelum akhirnya.
- `semua(K, …)` hanya mengambil hal yang fakta jenisnya berlaku pada T.

**Alternatif**
- *"Sekarang" tersedia di dalam aturan.* Ditolak: hasil berubah tanpa ada
  fakta yang berubah, dan tidak bisa dibaca kembali seperti keadaannya dulu.
- *Rentang tertutup di kedua ujung.* Ditolak: sewa 10–13 dan 13–15 dianggap
  bentrok, dan hari bisa terhitung dua kali (`uji/01-hitung.md`, S2 dan S3).
- *Aturan boleh membaca fakta per D yang lain.* Ditolak: apa yang dulu
  diketahui dibaca dengan memberi D, dan apa yang dulu dilaporkan dicatat
  sebagai fakta (keputusan 0033).

**Akibat**
- Fakta tentang sebuah kejadian sebaiknya berlaku sejak kejadiannya. Pedoman
  untuk setiap konsep ada di kamus.
