# 0033. Hasil yang dilaporkan dicatat sebagai fakta tentang laporannya

Tanggal: 2026-10-19
Status: diterima

**Latar**
Laporan pajak Oktober sudah dikirim dengan angka 12 juta. Lalu ada koreksi
fakta, dan hitungan ulangnya menjadi 12,5 juta. Angka yang sudah dikirim tetap
harus diingat, tanpa menjadikan hasil hitungan sebuah fakta.

**Keputusan**
- Hasil hitungan tetap bukan fakta.
- Yang dicatat sebagai fakta adalah **tindakan melaporkannya**, dengan laporan
  itu sebagai subjeknya: angka yang dilaporkan, kapan dikirim, dan dari sifat
  hitungan, parameter, T, dan D mana angka itu dihitung.
- Sifat untuk laporan seperti ini adalah isi, disediakan di kamus.

**Alternatif**
- *Hasilnya dicatat sebagai fakta saat dilaporkan.* Ditolak: ada dua kebenaran
  tentang pajak yang sama.
- *Tidak dicatat; cukup dihitung ulang per D tanggal pengiriman.* Ditolak:
  yang dikirim adalah peristiwa tersendiri. Angkanya bisa disesuaikan sebelum
  dikirim, dan susunan modulnya bisa sudah berbeda.

**Akibat**
- Selisih antara yang dilaporkan dan hitungan terkini selalu bisa ditemukan.
