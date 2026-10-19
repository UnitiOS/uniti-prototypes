# 0025. Tiga golongan angka: turunan, penetapan, perkiraan

Tanggal: 2026-10-19
Status: diterima

**Latar**
Percobaan sebelumnya berusaha membuat satu cara menghitung yang menampung
semua kompleksitas organisasi, dan setiap pola bisnis baru menuntut mesin
hitung baru. Padahal angka di sebuah organisasi datang dari sumber yang
berbeda-beda, dan tidak semuanya bisa atau perlu dihitung.

**Keputusan**
Setiap angka atau nilai yang bukan dicatat langsung tergolong ke salah satu dari
tiga golongan:

| Golongan | Ciri | Tempatnya |
|---|---|---|
| **Turunan** | Dari fakta, aturan, dan waktu yang sama, hasilnya selalu sama | Aturan hitung; hasilnya bukan fakta |
| **Penetapan** | Ada pilihan yang diambil seseorang | Fakta, dicatat lewat aksi |
| **Perkiraan** | Hasil model, tebakan, atau pencarian solusi | Fakta, dicatat lewat aksi dengan pelaku mesin atau AI dan tingkat keyakinan |

Aturan hitung hanya menangani turunan. Penetapan dan perkiraan selalu tercatat
lengkap dengan asal-usulnya, tetapi tidak dihitung oleh standar.

**Alternatif**
- *Satu bahasa hitung yang menampung semuanya.* Ditolak: harus menjadi bahasa
  pemrograman lengkap, yang tidak bisa dijamin selesai, tidak bisa dianalisis,
  dan tidak bisa diuji kesesuaiannya.
- *Penetapan dihitung dengan aturan bawaan.* Ditolak: pilihan manusia, misalnya
  pembayaran ini untuk faktur yang mana, tidak bisa diturunkan dari fakta lain.
  Bila ada kebijakan tetap ("yang tertua lebih dulu"), kebijakan itu menjadi
  turunan.

**Akibat**
- Standar tidak perlu menjadi bahasa pemrograman lengkap untuk menampung semua
  kenyataan.
- Disebut "penetapan", bukan "keputusan", supaya tidak tertukar dengan
  keputusan standar di folder ini.
