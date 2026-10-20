# Uji bentuk lintas domain

Status: selesai
Macam: uji acuan
Dibuka: 2026-10-20

## 1. Tujuan

Tahap 5 ([`keputusan/0004`](../keputusan/0004-cara-menulis.md)): membuktikan
bahwa setiap dokumen bentuk bisa dipakai di kenyataan, tidak hanya aturan
hitung. Ukurannya: **setiap dokumen bentuk punya paling sedikit satu contoh
yang dijalankan penghitung acuan.**

Cakupannya sengaja sempit. Uji ini hanya menguji bagian yang belum tersentuh
oleh 125 contoh di [`acuan/`](acuan/README.md), dan memakai ulang domain yang
sudah ada. Setiap temuan digolongkan menurut gerbang temuan
([`keputusan/0046`](../keputusan/0046-gerbang-temuan.md)).

## 2. Yang sudah teruji

Ke-38 kasus uji kertas dari 12 domain, titik batasnya, dan contoh syarat
sudah memakai sebagian besar bentuk:

| Dokumen | Sudah dijalankan mesin | Belum |
|---|---|---|
| `01-fakta` | Fakta pada (*T*, *D*), keenam ragam, pengganti dan koreksi | — |
| `02-alamat` | Alamat modul, nama singkat dan alamat lengkap, `pakai` dengan versi persis | Dua versi modul yang sama |
| `03-nilai` | Ketujuh jenis nilai, angka bersatuan, daftar tertutup | Pilihan ke daftar terbuka milik orang lain |
| `04-konsep` | Kartu sifat, `berlaku untuk` dan sifat wajib, sifat untuk konsep milik orang lain | Konsep turunan di contoh |
| `05-hubungan` | Hubungan susunan; modul yang tidak dipasang tidak berlaku (P1) | Masuk daftar lintas modul; jembatan |
| `06-aturan-hitung` | Seluruhnya | — |
| `07-perubahan` | — | Seluruhnya |
| `08-bukti` | Ketiga macam contoh, hasil yang diharapkan, contoh diganti | Kontrak antarversi dan antarmodul (§2.7, §2.8) |

## 3. Uji yang akan ditulis

| Uji | Domain | Yang diuji | Aturan |
|---|---|---|---|
| U1. Versi baru menambah sifat | Penyewaan (07 §4) | Fakta yang dicatat dengan versi 1 terbaca oleh versi 2; sifat baru kosong; mesin menghitung satu **tambah** | UBAH-2, 5, 6, 13; 07 §2.6 |
| U2. Pemakai terikat versi persis | Penyewaan dan toko | Toko yang memakai versi 1 tidak berubah karena versi 2 ada. Saat toko pindah ke versi 2, contohnya dijalankan ulang | UBAH-14, 15; BUKTI-24 |
| U3. Perilaku berubah | Kamus penyusutan (08 §2.7) | Versi 4 mengubah pembulatan. Contoh lama gagal, ditandai diganti dengan alasan, dan dilaporkan dengan hasil lama dan baru. Contoh yang hilang atau gagal tanpa ditandai menghalangi pembekuan | UBAH-6; BUKTI-20, 21, 22 |
| U4. Laporan gabungan | Klinik dan apotek (05 §4) | Dua modul menambah pilihan `bpjs` ke daftar terbuka kamus; laporan gabungan dihitung dengan aturan hitung; konsep turunan ikut terbaca dengan induknya | 03 §2.6; HUBUNGAN-3, 5, 9; KONSEP-12 |

Kontrak antarversi dijalankan tanpa bentuk baru. Contoh punya alamat (02
§2.1), dan setiap alamat sebuah versi tetap ada di versi berikutnya (UBAH-6).
Jadi versi baru selalu memuat contoh versi lama, dan menjalankan contoh versi
baru sama dengan menjalankan contoh lama dengan aturan baru. Penghitung acuan
perlu satu bagian baru: membandingkan dua versi sebuah modul.

## 4. Celah yang sudah terlihat

| No | Celah | Golongan menurut 0046 | Usulan |
|---|---|---|---|
| L1 | Notasi acuan tidak punya cara menulis **jembatan**, sehingga contoh klinik dan apotek di 05 §4 tidak bisa ditulis di modul | Lolos: muncul dari contoh di 05, dan tanpa notasi modul berjembatan tidak bisa dibekukan | Satu baris kepala di lampiran A: `jembatan ‹alamat› sama_persis ‹alamat atau IRI›`, juga `lebih_luas`, `lebih_sempit`, dan `mirip`, dengan `catatan.‹bahasa›` bila perlu. Jembatan tidak dibaca aturan hitung (HUBUNGAN-9) |
| L2 | Penanda **usang** dan **ditarik** tidak punya notasi | Ditunda: menurut 07 §2.4 keduanya pernyataan pemilik di luar versi, dan tempatnya ditunda ke v0.2 ([`keputusan/0048`](../keputusan/0048-kepemilikan-ke-v02.md)) | — |

## 5. Yang tidak diuji mesin

Sebagian aturan tidak bisa diperiksa dari tulisan modul dan contoh saja,
misalnya pendaftaran nama pemilik (ALAMAT-5), siapa membekukan sebuah versi
(UBAH-3), dan anjuran seperti ALAMAT-12 dan HUBUNGAN-11. Aturan seperti itu
diperiksa dengan membaca, bukan dengan penghitung acuan.

## 6. Kriteria selesai

1. Setiap dokumen bentuk punya paling sedikit satu contoh yang dijalankan
   penghitung acuan.
2. U1 sampai U4 lulus, dan setiap hasil yang sengaja diubah membuatnya gagal.
3. Setiap temuan sudah digolongkan menurut 0046.

## 7. Hasil

Ketiga kriteria terpenuhi. Kasusnya di
[`acuan/kasus/15-perubahan.md`](acuan/kasus/15-perubahan.md) dan
[`acuan/kasus/16-hubungan.md`](acuan/kasus/16-hubungan.md), 11 contoh, dan
semuanya lulus. Pembanding versi ada di `acuan/program/versi.py`, dengan 15
uji kecil di `acuan/operasi/uji_versi.py`. Seluruhnya 136 contoh dan 160 uji
lulus.

| Uji | Hasil mesin |
|---|---|
| U1 | `rudi/penyewaan` v1 ke v2: satu **tambah**, seperti 07 §4. Contoh versi 1 tetap lulus di versi 2 |
| U2 | Toko versi 1 tetap terpasang dengan penyewaan versi 1. Toko versi 2 memakai versi 2, contoh lamanya lulus, dan sewa lama terbaca dengan sifat baru yang kosong |
| U3 | Kamus penyusutan v3 ke v4: satu tambah, dua ubah, dan satu perilaku berubah, "999.999 IDR → 1.000.011 IDR", dengan alasan pemiliknya. Contoh yang hilang dilaporkan melanggar UBAH-6, dan contoh yang gagal tanpa ditandai diganti menghalangi pembekuan |
| U4 | Laporan BPJS gabungan klinik dan apotek: 230.000, termasuk pembayaran dengan konsep turunan. Tanpa modul apotek, pilihan apotek tidak bisa disebut (HUBUNGAN-5) |

Pembanding versi juga melaporkan perubahan yang mengubah arti (UBAH-7, 04
§2.9), misalnya sifat tanggal yang menjadi saat, dan sifat yang menjadi wajib.

Temuan:

- **L1**, notasi jembatan: ditetapkan di
  [`keputusan/0049`](../keputusan/0049-pelengkap-dari-uji-lintas-domain.md).
  Jembatan ditulis sebagai bagian kartu, karena `04` sudah menjadikannya
  bagian kartu, bukan sebagai baris kepala sendiri seperti usulan semula.
- **L2**, notasi usang dan ditarik: ditunda ke v0.2.
- **L3**, jembatan untuk pilihan di dalam daftarnya sendiri: ditunda, karena
  tidak ada kasus yang membutuhkannya.
- **L4**, arti menghapus `berlaku untuk` di versi berikutnya: ditunda, karena
  tidak ada kasus yang membutuhkannya. Pembanding versi melaporkannya sebagai
  ubah.

Dua kesalahan tulisan saat menulis kasus berasal dari kasusnya, bukan dari
standar. Sifat hitungan bernama `bpjs` bentrok dengan pilihan `bpjs`, dan
pembaca dengan benar meminta alamat lengkap (TULIS-9).
