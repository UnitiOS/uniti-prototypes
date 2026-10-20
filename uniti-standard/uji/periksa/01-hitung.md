# Pemeriksaan angka: uji kertas aturan hitung

Status: selesai, putaran 1
Diperiksa: 2026-10-19
Yang diperiksa: [`uji/01-hitung.md`](../01-hitung.md)

## 1. Tujuan

Memastikan bahwa hasil yang diharapkan di uji kertas memang benar, dengan
menghitungnya ulang **tanpa melihat aturan hitung dan tanpa melihat jawaban
penulis uji**.

## 2. Cara

1. Penulis uji menulis ulang 34 kasus yang bisa dihitung sebagai **soal** dalam
   bahasa biasa: fakta, kebijakan, dan pertanyaan saja, tanpa aturan dan tanpa
   jawaban ([`01-hitung-soal.md`](01-hitung-soal.md)). Empat kasus penetapan
   dan perkiraan (B1–B4) tidak ikut, karena tidak ada angka yang dihitung.
2. Sebuah agen AI yang terpisah, tanpa akses ke percakapan maupun berkas
   standar, menghitung setiap soal dengan pecahan pasti dalam program kecil
   ([`01-hitung.py`](01-hitung.py)), lalu melaporkan setiap bagian soal yang
   menurutnya ambigu.
3. Hasilnya dibandingkan dengan uji kertas, angka demi angka.

## 3. Batas pemeriksaan ini

- Pemeriksanya **agen AI dari keluarga model yang sama** dengan penulis uji,
  bukan akuntan manusia. Kesalahan cara berpikir yang sama bisa saja
  terulang.
- Soalnya ditulis oleh **penulis uji**. Bila soal itu sendiri salah menangkap
  maksud kasus, kesalahan itu ikut terbawa.
- Yang diperiksa adalah **angka**, bukan apakah kebijakannya lazim menurut
  akuntansi atau hukum.

Pemeriksaan oleh akuntan manusia tetap dianjurkan sebelum kasus-kasus ini
dipakai sebagai uji resmi.

## 4. Hasil

| | Banyaknya |
|---|---|
| Kasus diperiksa | 34 |
| Baris hasil dari program pemeriksa (sebagian memuat beberapa angka) | 64, ditambah 4 bacaan alternatif |
| Hal yang berbeda dengan uji kertas | **1** (P1, muncul di dua baris) |

**Satu yang berbeda: P1, organisasi tanpa modul sewa.** Uji kertas menulis
stok tersedia **8** untuk 6 dan 9 Oktober. Pemeriksa menghitung **7**: 10
diterima dikurangi 3 dijual. Pemeriksa benar, dan uji kertas sudah
diperbaiki.

Semua angka lain sama persis, termasuk yang paling rawan: pembacaan pada dua
waktu (K1), kurs yang tidak ada (K2), sisa pembulatan (K4, K5, K6), FIFO dan
rata-rata bergerak (P2, P3), prorata (G3, L1), bunga majemuk dan harian (J1,
J2), dan pembulatan di titik setengah (E3).

## 5. Temuan dari laporan pemeriksa

Pemeriksa mencatat 32 hal yang ambigu atau kurang. Yang berpengaruh:

**Kesalahan di soal, bukan di uji kertas.**
- **J2.** Soal menulis bunga "1–31 Okt" dengan tanda pisah, padahal kebiasaan
  di soal yang sama menyatakan tanda pisah tidak menyertakan tanggal akhir.
  Dibaca harfiah, hasilnya 85.479, bukan 88.110. Uji kertas sendiri memakai
  periode Oktober sebagai rentang 1 Oktober sampai sebelum 1 November, sehingga
  88.110 tetap benar. Pelajarannya: **periode sebaiknya selalu ditulis sebagai
  "dari … sampai sebelum …"**, bukan dengan tanda pisah.

**Kebijakan yang tersirat, kini ditulis jelas di uji kertas.**
- **K4, K6.** Penyusutan dan pendapatan satu bulan diakui penuh sejak tanggal
  1 bulan itu. Bila yang diakui hanya bulan yang sudah selesai, hasilnya lain.
  Keduanya sah; ini pilihan isi.
- **K6.** "Diterima di muka" hanya benar bila seluruh kontrak dibayar di depan.
  Tanpa itu, angkanya adalah "belum diakui".
- **J3.** Pembayaran kedua ikut melunasi C3 yang belum jatuh tempo. Ini juga
  kebijakan; bila hanya cicilan yang sudah jatuh tempo yang boleh dilunasi,
  hasilnya lain.

**Batas yang belum teruji.** Beberapa kasus tidak menyentuh titik batasnya,
sehingga aturan di `06-aturan-hitung` belum benar-benar terbukti di sana:

| Yang belum teruji | Kasus | Usulan contoh tambahan |
|---|---|---|
| Pemecah seri untuk sisa terbesar | K5 | Dua departemen dengan pecahan yang sama |
| Median untuk banyak data genap | C2 | Enam waktu tunggu |
| Pembulatan biasa dibanding ke genap | E3 (93,75 → 93,8 di kedua cara) | 0,125 dibulatkan ke 0,01 |
| Hari batas rentang setengah terbuka | P1, R1 | Stok pada 8 Okt; poin pada 15 Jan 2027 |
| Batas "≤" | O2 | Pembelian tepat 10.000.000 |

Contoh-contoh ini ditambahkan saat penghitung acuan dibuat, sehingga titik
batasnya teruji oleh mesin. Sudah dijalankan dan lulus: langkah 5 di
[`acuan/README.md`](../acuan/README.md).

**Bukan masalah bentuk.** Pemeriksa juga mencatat bahwa lapisan pajak (G1)
dan aturan lembur (G2) lebih sederhana daripada ketentuan nyata di Indonesia.
Itu disengaja: angka di uji kertas adalah contoh isi, bukan ketentuan pajak
atau ketenagakerjaan.

## 6. Berkas

| Berkas | Isinya |
|---|---|
| [`01-hitung-soal.md`](01-hitung-soal.md) | Soal persis seperti yang diberikan ke pemeriksa, termasuk kekurangan di J2 |
| [`01-hitung.py`](01-hitung.py) | Program pemeriksa, apa adanya. Dijalankan dengan `python -I 01-hitung.py` |
