# 0005. Fakta tidak punya waktu selesai

Tanggal: 2026-10-17
Status: diterima

**Latar**
Sebuah fakta bisa berhenti berlaku: harga berganti, keanggotaan berakhir.
Pertanyaannya, apakah setiap fakta menyimpan waktu mulai dan waktu selesai,
atau hanya waktu mulai.

**Keputusan**
Fakta hanya punya **waktu berlaku** (sejak kapan benar). Sebuah fakta berakhir
ketika ada fakta lain yang menggantinya atau mengakhirinya, dengan waktu
berlakunya sendiri. Bila sebuah organisasi perlu mencatat tanggal selesai yang
sudah diketahui sebelumnya, misalnya "kontrak berakhir 31 Desember", itu dicatat
sebagai isi (sebuah sifat), bukan bagian dari bentuk fakta.

**Alternatif**
- *Setiap fakta punya waktu mulai dan waktu selesai.* Ditolak: ketika sesuatu
  berakhir, waktu selesai fakta lama harus disunting, padahal fakta tidak boleh
  disunting.

**Akibat**
- Ragam penggantian dan pengakhiran ada di bentuk fakta (keputusan 0006).
- Setiap fakta terhubung dengan fakta yang mengikutinya, seperti kalimat yang
  merujuk kalimat sebelumnya.
