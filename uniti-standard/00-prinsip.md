# Prinsip

Status: draf

Dokumen ini mengikat seluruh standar. Setiap bentuk di bagian A dan setiap isi
di bagian B harus bisa dijelaskan dengan prinsip-prinsip di sini. Bila sebuah
aturan bertentangan dengan prinsip, yang diperbaiki adalah aturannya.

---

## 1. Tujuan

Setiap organisasi (usaha, klinik, sekolah, lembaga) menyimpan dua hal:

- **fakta**: apa yang terjadi dan apa yang benar, misalnya "Budi menyewa dua
  tenda pada 6 Oktober";
- **logika**: apa yang dicatat dan bagaimana angkanya dihitung, misalnya
  "jumlah tenda yang sedang disewa adalah yang keluar dikurangi yang kembali".

Di kebanyakan sistem, keduanya tercampur di dalam kode dan tabel buatan satu
pembuat. Akibatnya bagian buatan orang yang berbeda sulit digabungkan, data
lama rusak ketika sistem berganti, dan pengetahuan sebuah organisasi terkunci di
satu perangkat lunak.

Standar Uniti memisahkan keduanya dan memberi keduanya **satu bentuk bersama**,
supaya:

1. isi buatan siapa pun bisa dipakai bersama isi buatan orang lain tanpa
   konflik;
2. fakta tidak pernah hilang dan tidak pernah rusak, apa pun yang berubah;
3. manusia dan mesin, termasuk AI, bisa membaca, memeriksa, dan menyusun isi
   dari domain mana pun dengan cara yang sama.

Standar ini dimulai dari kebutuhan **enterprise**, tetapi bentuknya tidak
terbatas pada enterprise. Arahnya adalah satu bentuk untuk pengetahuan
organisasi apa pun.

## 2. Cakupan

**Yang diatur standar ini:**
- bentuk fakta, alamat, nilai, konsep, hubungan, aturan hitung, perubahan,
  bukti, dan kepemilikan (bagian A);
- aturan masuk kamus bersama, bentuk kartu konsep, dan daftar kode luar yang
  dipakai (bagian B);
- isi kamus bersama yang pertama (bagian B).

**Yang tidak diatur:**
- isi khusus satu domain atau satu organisasi (itu milik modul);
- perangkat lunak, database, bahasa pemrograman, dan format penyimpanan;
- tampilan, layar, dan cara orang berinteraksi;
- keamanan, hak akses, dan cara masuk ke sistem (dibahas kelak, terpisah).

## 3. Tiga lapis

| Lapis | Perumpamaan | Isinya | Sifat |
|---|---|---|---|
| **Bentuk** | Tata bahasa | Cara mencatat apa pun. Tidak memuat satu konsep domain pun | Tetap. Hanya bertambah, sangat jarang |
| **Kamus** | Kata-kata bersama | Konsep yang dibutuhkan banyak organisasi di banyak domain, misalnya pihak dan transaksi | Fleksibel. Tumbuh mengikuti aturan masuk kamus |
| **Modul** | Cerita | Konsep dan logika satu bidang atau satu organisasi, misalnya penyewaan alat atau jadwal klinik | Bebas. Ditulis siapa pun |

Bentuk adalah satu-satunya lapis yang distandarkan secara ketat. Kamus dan
modul adalah **isi**, dan isi selalu ditulis dalam bentuk.

## 4. Prinsip

**P1. Bentuk tetap, isi bebas.**
Yang distandarkan adalah bentuknya. Isinya boleh apa saja: mengikuti standar
luar, dibuat sendiri, atau keduanya, selama ditulis dalam bentuk ini.

**P2. Bentuk tidak memuat isi.**
Tidak ada konsep milik satu domain di bagian A, sekecil apa pun. Kalau sebuah
gagasan hanya masuk akal untuk sebagian domain, tempatnya di kamus atau modul.

**P3. Bentuk sekecil mungkin.**
Sesuatu masuk bentuk hanya bila tanpanya fakta tidak bisa dicatat dengan benar,
atau isi dari pembuat yang berbeda tidak bisa dipakai bersama. Semakin kecil
bentuknya, semakin kecil kemungkinannya salah, dan semakin lama ia bertahan.

**P4. Tumbuh hanya dengan menambah.**
Bentuk, kamus, dan modul berubah hanya dengan menambah: versi baru, aturan
baru, konsep baru. Yang sudah ada tidak pernah diedit atau dihapus. Arti lama
tetap berlaku untuk segala sesuatu yang dicatat dengan arti itu.

**P5. Fakta tidak pernah hilang.**
Fakta hanya ditambahkan. Koreksi dan penarikan adalah fakta baru yang menunjuk
fakta lama. Apa yang diketahui pada hari mana pun selalu bisa dibaca kembali.

**P6. Tidak ada konflik, karena dirancang begitu.**
Setiap hal punya alamat unik yang memuat pemiliknya. Dua pembuat yang memakai
nama yang sama tidak pernah bertabrakan. Dua isi yang berbeda untuk hal yang
sama bisa hidup berdampingan dan dihubungkan, tanpa salah satunya harus kalah.

**P7. Setiap isi punya pemilik.**
Hanya pemilik yang boleh menulis isi di bawah alamatnya. Orang lain yang butuh
perubahan bisa mengusulkannya, menyalin ke alamat sendiri, atau menambahkan
keterangan di modulnya sendiri.

**P8. Pakai yang sudah ada sebelum membuat sendiri.**
Daftar kode yang sudah baku dipakai langsung. Konsep yang punya padanan di
standar luar menyebut padanannya. Konsep baru dibuat hanya bila belum ada yang
cocok. (Rincian di §5.)

**P9. Setiap isi membuktikan dirinya.**
Logika membawa contoh: beberapa fakta dan hasil yang harus keluar darinya.
Isi diterima hanya bila semua contohnya terbukti.

**P10. Terbaca manusia dan mesin.**
Setiap konsep punya arti dalam bahasa manusia dan label dalam bahasa
penggunanya. Setiap aturan, bila mungkin, bisa diperiksa mesin. Bentuk yang
hanya bisa dipahami salah satunya dianggap belum selesai.

**P11. Bebas dari implementasi.**
Standar tidak bergantung pada perangkat lunak, database, atau format
penyimpanan apa pun. Perangkat lunak yang mengikuti standar boleh dibuat
siapa pun.

**P12. Universal harus diuji, bukan diklaim.**
Setiap bentuk diuji dengan beberapa domain yang berbeda sebelum dinyatakan
stabil. Bentuk yang hanya muat untuk satu domain belum universal.

## 5. Tiga cara berhubungan dengan standar luar

| Jenis | Sikap | Contoh |
|---|---|---|
| **Daftar kode** yang sudah baku | **Dipakai langsung**, tidak dibuat ulang | kode mata uang, satuan, negara, bahasa |
| **Konsep** yang punya padanan | **Milik Uniti**, dengan **jembatan** ke padanannya | konsep "pihak" menyebut padanannya di standar lain |
| **Hal yang belum ada standarnya** | **Milik Uniti sepenuhnya**, dijelaskan di standar ini | bentuk perubahan berversi, contoh sebagai kontrak |

Jembatan tidak membuat Uniti bergantung pada standar luar. Bila standar luar
berubah atau hilang, konsep Uniti tetap berarti sama.

## 6. Kata aturan

Aturan di standar ini memakai lima kata berikut, ditulis dengan huruf besar
bila dipakai sebagai aturan:

| Kata | Artinya | Padanan |
|---|---|---|
| **WAJIB** | Harus dipenuhi, tanpa pengecualian | MUST |
| **TIDAK BOLEH** | Dilarang, tanpa pengecualian | MUST NOT |
| **SEBAIKNYA** | Dipenuhi kecuali ada alasan kuat yang dicatat | SHOULD |
| **SEBAIKNYA TIDAK** | Dihindari kecuali ada alasan kuat yang dicatat | SHOULD NOT |
| **BOLEH** | Diizinkan, tidak diwajibkan | MAY |

Padanannya mengikuti kebiasaan dokumen standar internasional (RFC 2119).

## 7. Mengikuti standar

- **Isi** (kamus atau modul) mengikuti Standar Uniti bila ditulis dalam bentuk
  bagian A dan memenuhi semua aturan WAJIB dan TIDAK BOLEH di sana.
- **Perangkat lunak** mengikuti Standar Uniti bila ia menerima isi yang
  mengikuti standar, menolak isi yang tidak, dan menjaga semua aturan bagian A
  terhadap fakta yang disimpannya.

Cara membuktikan kesesuaian, berupa sekumpulan uji yang bisa dijalankan siapa
pun, ditetapkan di [`bentuk/08-bukti.md`](bentuk/08-bukti.md) §2.9. Isi ujinya
disusun saat v0.1 dikunci ([`keputusan/0052`](keputusan/0052-uji-singkat-lalu-dikunci.md)).
