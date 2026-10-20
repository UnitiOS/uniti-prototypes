# Uji singkat

Status: selesai; v0.1 siap dikunci di tahap 8 (§8)
Macam: uji kertas dan uji acuan
Dibuka: 2026-10-20

## 1. Tujuan

Tahap 7 ([`keputusan/0052`](../keputusan/0052-uji-singkat-lalu-dikunci.md))
tidak menguji standar seperti menguji sistem. Uji ini hanya memastikan dua
hal sebelum v0.1 dikunci:

- standar **masuk akal**;
- standar secara logika **lebih baik dari prototipe** (P2), yaitu sistem yang
  dibangun sebelum standar ada.

Ada tiga pertanyaan, dan daftarnya tertutup:

| No | Pertanyaan | Cara |
|---|---|---|
| 7.1 | Apakah standar menyelesaikan masalah yang ditemukan di prototipe? | 14 masalah, di atas kertas, ditambah kasus [`18-tukar-modul.md`](acuan/kasus/18-tukar-modul.md) yang dijalankan penghitung acuan |
| 7.2 | Apakah ada yang hilang? Yang sudah bekerja baik di prototipe dan termasuk cakupan standar harus punya tempat di standar | Di atas kertas |
| 7.3 | Apakah standar masuk akal sebagai satu kesatuan? Yang dicari adalah pertentangan antardokumen, ukurannya, dan jangkauan perubahan | Di atas kertas, ditambah satu pembacaan pembanding oleh agen terpisah |

**Lebih baik dari prototipe** artinya:
- 7.1 menjawab sebagian besar masalah;
- 7.2 tidak menemukan kemampuan yang hilang.

## 2. Aturan main

Aturan mainnya diputuskan di 0052 butir 2:
- hanya penghalang H1 sampai H4 yang diperbaiki;
- temuan lain ditulis satu baris di §7;
- rem darurat berlaku bila ada lebih dari lima penghalang, atau satu
  penghalang di fakta, alamat, atau perubahan;
- setiap langkah diakhiri laporan kepada pemilik.

## 3. Hasil 7.1: masalah prototipe

Masalah diambil dari dokumen prototipe:
- `P2.md` §6.1 dan §6.2;
- `DESIGN_NOTES.md` §1;
- `ECOSYSTEM_PLAN.md` §1.3 dan §8.

Daftarnya ditutup pada 14 masalah sebelum jawabannya dicari.

Kolom **putusan** memakai lima kata:

| Putusan | Artinya |
|---|---|
| **dijawab** | Bentuk menyelesaikan masalahnya |
| **dijawab bersyarat** | Bentuk menyediakan tempatnya, tetapi hanya berhasil bila pembuat modul memakainya |
| **cara lain** | Masalahnya hilang karena standar mengambil jalan lain |
| **sebagian** | Hanya sebagian yang dijawab |
| **ditunda** | Sengaja di luar v0.1 |

| No | Masalah di prototipe | Jawaban standar | Bukti | Putusan |
|---|---|---|---|---|
| M1 | Aplikasi menulis nama milik modul lain. Bila modulnya ditukar, aplikasinya putus ("import tanpa interface", DESIGN_NOTES §1.2) | Aturan ditulis terhadap konsep bersama dan turunannya (KONSEP-12), atau lewat hitungan terbuka (06 §2.11). Aturan yang sengaja menunjuk nama milik satu modul tetap putus bila modulnya ditukar | Kasus 18 `tenda_keluar_dua_modul`; kasus 02 P1 | dijawab bersyarat |
| M2 | Modul terikat ke kelas milik pemakainya, misalnya modul persediaan yang menunjuk bahan milik toko roti (DESIGN_NOTES §1.3) | Modul menunjuk konsep kamus. Sifat tambahan ditempelkan lewat "berlaku untuk" tanpa mengubah kamus (04 §2.3) | Kasus 17: toko dan sekolah memakai kamus yang sama | dijawab bersyarat |
| M3 | Saat modul ditukar, setiap kolom stok digandakan menjadi lama, baru, dan total (ECOSYSTEM §1.3) | Satu hitungan atas konsep bersama menghitung semua turunannya. Bila sumbernya modul-modul yang tidak saling kenal, dipakai hitungan terbuka dengan sumbangan (0031) | Kasus 18; kasus 02 P1, termasuk organisasi yang tidak memasang modul Rudi | dijawab |
| M4 | Sewa lama tidak bisa dikembalikan lewat kasir baru, karena pengembalian kasir baru hanya menunjuk pesanannya sendiri (P2 §6.1, ECOSYSTEM §1.3) | Rujukan menerima hal yang tergolong turunan konsep yang dirujuk (NILAI-16) | Kasus 18 `kembali_lewat_kasir_baru` diterima. `kembali_lewat_kasir_lain` ditolak, karena kasir itu tidak memakai konsep bersama | dijawab bersyarat |
| M5 | Dua modul tidak bisa memakai nama kelas yang sama, dan dua modul dengan prefix yang sama berbagi predikat (ECOSYSTEM §1.3, P2 §6.2) | Setiap alamat memuat pemilik dan modulnya (02, P6) | Kasus 16: pilihan `bpjs` di dua modul | dijawab |
| M6 | Data yang dicatat dengan modul lama hanya terbaca oleh aturan modul lama, dan tidak ada cara menyatakan bahwa dua modul berarti sama (P2 §6.1) | Jembatan menyatakan kesamaan arti, tetapi hanya sebagai keterangan (HUBUNGAN-9). Penggabungan ditulis sebagai aturan hitung, atau lewat konsep induk bersama | Kasus 16 `bpjs_gabungan_oktober`; kasus 18 | cara lain |
| M7 | Peran `Flow` dan `moment` di core tidak pernah diisi atau dibaca (P2 §6.1, ECOSYSTEM §8) | Lapis dasar hanya berisi bentuk, tanpa konsep (0002). Tanggal kejadian adalah waktu berlaku fakta (01 §2.5) | Semua kasus ditulis tanpa peran core | dijawab |
| M8 | Total terhitung dua kali dan tanda angka terbalik, karena arti angka tidak ditulis (prototipe tahap 2.8) | Setiap sifat angka wajib menyatakan arah dan besaran (NILAI-5, NILAI-17), dan sumbangan wajib sama arahnya (0031) | Kasus 01–12 | dijawab |
| M9 | Pemeriksaan antarversi hanya membandingkan nama, bukan arti (P2 §6.1) | Jenis perubahan dihitung mesin (07 §2.2), perubahan arti diatur (04 §2.9), dan contoh versi lama dijalankan ulang (BUKTI-19, BUKTI-24) | Kasus 15 | dijawab |
| M10 | Mekanisme yang belum ada di prototipe: saringan nilai, rujukan dua lompatan, hitungan di atas hitungan, sifat bernilai banyak (P2 §6.1) | Inti hitung tingkat 1 (06 §2.5) | 143 contoh penghitung acuan | dijawab |
| M11 | Satu catatan tidak bisa menghasilkan catatan lain (*posting*) (P2 §6.1) | Hasil hitungan bukan fakta (0008). Saldo dihitung langsung dari kejadiannya, jadi catatan turunan tidak perlu disimpan | Kasus 01 keuangan | cara lain |
| M12 | Istilah dinyatakan ratusan kali tetapi tidak dibaca aturan mana pun (DESIGN_NOTES §1.4) | Untuk kamus: "dibutuhkan, bukan dibayangkan" (`isi/README.md` §3). Untuk modul, memeriksa istilah yang tidak terpakai adalah pekerjaan alat, bukan bentuk | — | sebagian |
| M13 | Pemilik nama tidak didaftarkan, dan tidak ada login (P2 §6.1) | Pemilik dan tata kelola di `09`, yang ditunda ke v0.2 (0048). Login di luar cakupan (00 §2) | — | ditunda |
| M14 | Fakta terikat ke sistemnya: log yang dicatat sebelum perubahan registry tidak terbaca lagi (P2 §6.1) | Bentuk fakta tidak bergantung pada perangkat lunak (P11). Alamat tidak berubah antarversi, sehingga fakta lama tetap terbaca (07 §2.6) | Kasus 15, kasus 18 | dijawab |

**Jumlahnya:**
- dijawab: 7 (M3, M5, M7, M8, M9, M10, M14);
- dijawab bersyarat: 3 (M1, M2, M4);
- cara lain: 2 (M6, M11);
- sebagian: 1 (M12);
- ditunda: 1 (M13).

**Penghalang: tidak ada.** Setiap kasus bisa ditulis, dan tidak ada aturan
yang bisa dibaca dua cara.

### Yang terlihat dari 7.1

1. **Modularitas di standar bergantung pada konsep bersama.** Tiga masalah
   modularitas yang terpenting, M1, M2, dan M4, dijawab dengan cara yang
   sama: modul menunjuk konsep bersama, lalu menurunkan atau menempelkan
   miliknya sendiri. Bentuk menyediakan tempatnya, tetapi tidak bisa memaksa
   dua pembuat yang tidak saling kenal memakainya. Kasus 18
   `kembali_lewat_kasir_lain` memperlihatkan bahwa kasir yang tidak memakai
   konsep bersama gagal persis seperti di prototipe. Jadi keberhasilannya
   ditentukan oleh **isi**, yaitu kamus dan konsep bersama per domain, bukan
   oleh bentuk. Ini sejalan dengan 0002.
2. **Perbedaan dengan prototipe ada di letak jawabannya.** Prototipe
   menjawab masalah yang sama dengan **peran di core** (`Thing`, `Resource`,
   `Event`, `Flow`). Peran itu adalah isi yang dikunci di lapis dasar, dan
   sebagian tidak pernah terpakai. Standar menaruh jawabannya di isi, yang
   boleh tumbuh dan boleh salah tanpa merusak bentuk.
3. **Dua masalah hilang karena jalannya lain, bukan karena ditambal.**
   Untuk M6 dan M11, standar sengaja tidak menyediakan penyelarasan otomatis
   atau catatan turunan. Keduanya diganti dengan aturan hitung, sehingga
   tetap ada satu sumber kebenaran.

## 4. Hasil 7.2: yang tidak boleh hilang

Daftar ini memuat yang sudah bekerja di prototipe dan termasuk cakupan
standar, yaitu fakta, alamat, nilai, konsep, hubungan, hitung, perubahan, dan
bukti. Sumbernya:
- `README.md` prototipe §1;
- `P2.md` §2 dan §5;
- `components/standard`.

Tampilan, agen, dan biaya model tidak termasuk, karena di luar cakupan
standar (00 §2). Daftarnya ditutup pada 24 hal sebelum dicocokkan.

Kolom **putusan** memakai empat kata:

| Putusan | Artinya |
|---|---|
| **ada** | Standar memuatnya |
| **sengaja beda** | Standar mengambil jalan lain dengan alasan tertulis |
| **cara lain** | Kebutuhannya terpenuhi tanpa bentuk |
| **perlu keputusan** | Pemilik harus memutuskan sebelum v0.1 dikunci |

| No | Yang bekerja di prototipe | Di standar | Putusan |
|---|---|---|---|
| K1 | Log hanya bertambah. Koreksi menunjuk catatan lama, dan apa yang dulu dipercaya tetap terbaca | Ragam fakta dan pembacaan pada dua waktu (01 §2.3, §2.5, P5) | ada |
| K2 | Dua jam waktu. Waktu dicatat diisi sistem | Waktu berlaku dan diketahui per (01 §2.5). Waktu dicatat tidak boleh diisi pelaku (FAKTA-15) | ada |
| K3 | Penarikan tanpa nilai: sasarannya hilang, dan yang berlaku sebelumnya berlaku lagi | Penarikan (01 §2.3), dibuang di langkah 2 pembacaan | ada |
| K4 | Satu intent per aksi, berisi pelaku, agen, nama aksi, kode alasan, dan catatan | Aksi dengan pelaku, penyetuju, nama aksi, dan alasan (01 §2.4). AI adalah pelaku, dan penyetujunya wajib (FAKTA-20) | ada |
| K5 | `source`, `confidence`, dan `authority` di setiap catatan | Sumber wajib; keyakinan dan wewenang boleh (01 §2.4). Letaknya di aksi, bukan di setiap fakta. Fakta dengan keyakinan berbeda dicatat dengan aksi terpisah | ada |
| K6 | Entitas hanya identitas; kelasnya sendiri sebuah pernyataan | Hal (01 §2.2) dan fakta jenis (04 §2.5) | ada |
| K7 | Setiap catatan menyebut versi modul yang dipakai | Versi acuan (07 §2.6) | ada |
| K8 | Versi modul dibekukan dan tidak pernah berubah. Pemakai menyebut versi persis | UBAH-1, 07 §2.5 | ada |
| K9 | Predikat adalah URI penuh per modul, sehingga dua modul tidak pernah berbagi predikat | Alamat memuat pemilik dan modul (02) | ada |
| K10 | Modul hanya menulis di bawah namanya sendiri, dan menambah sifat ke milik modul lain sebagai *facet* | P7. "Berlaku untuk" dari pihak lain, tanpa wajib (04 §2.3) | ada |
| K11 | Seal satu-satunya gerbang. Versi tidak bisa dibekukan selama ada contoh yang gagal | Gerbang pembekuan (BUKTI-18) | ada |
| K12 | Contoh bisnis dengan angka yang diharapkan sebagai kontrak, dibaca pada dua jam | 08, BUKTI-10 | ada |
| K13 | Satuan dan arah angka dipilih dari daftar tertutup. Compiler menolak menjumlah satuan atau arah yang berbeda | Besaran dan satuan (NILAI-5 s.d. 7), empat arah yang sama artinya (NILAI-17), sumbangan wajib sama arahnya (0031), aljabar satuan (06 §2.8) | ada |
| K14 | Arti setiap tanggal dipilih dari empat: terjadi, dicatat, mulai berlaku, diharapkan | Dua dari empat menjadi bagian fakta, yaitu waktu dicatat dan waktu berlaku. Tanggal kejadian adalah waktu berlaku (T15). Sisanya ditulis di arti kartu sifat | sengaja beda |
| K15 | Satu bahasa untuk semua nama (Inggris), dengan label dalam bahasa orangnya | Alamat hanya huruf Latin dasar, dan label per bahasa (02, 04 §2.6). Bahasa nama tidak ditetapkan, sedangkan notasi acuan dan kamus memakai bahasa Indonesia | **perlu keputusan** (§6.1) |
| K16 | Setiap kelas dan slot punya deskripsi | Arti wajib di bentuk lengkap (KONSEP-1, KONSEP-3, TULIS-17) | ada |
| K17 | Nilai yang tidak dicatat adalah kosong, bukan nol | Kosong (06 §2.9) | ada |
| K18 | Setiap sel bisa ditelusuri ke pernyataannya. Tabel turunan boleh dibuang lalu dibangun ulang dengan hasil yang sama | Jejak (06 §2.14), proyeksi (06 §2.15), hasil hitungan bukan fakta (0008) | ada |
| K19 | Penolakan sebagai data: kode tertutup, letak, harapan dan kenyataan | Catatan penolakan dengan aturan, hal, dan waktu (06 §2.12, §2.13). Jalan keluar yang ditawarkan kepada orang adalah pekerjaan alat | ada |
| K20 | Graph yang benar tetap bisa dibekukan walau compiler belum bisa menghitungnya. Kolomnya ditandai "menunggu" | Pembekuan tidak bergantung pada implementasi. Implementasi menolak memasang modul yang memuat aturan di atas tingkatnya (08 §2.9), sehingga tidak ada pemasangan sebagian | sengaja beda (S4) |
| K21 | Data rekaan menandai dirinya (`purpose: demonstration`) | Tidak ada bagian aksi untuk itu. Data rekaan dicatat di organisasi rekaan, dengan log sendiri | cara lain |
| K22 | Versi mencatat siapa dan kapan membekukannya, ditambah transkrip pembuatannya | UBAH-3. Transkrip adalah pekerjaan alat | ada |
| K23 | Satu kolom menjumlah beberapa sumber, dan komposisinya eksplisit, bukan dijumlah otomatis lewat peran | Hitungan terbuka dan sumbangan (0031) | ada |
| K24 | Pelanggan dan pemasok adalah kedudukan di transaksi, bukan kelas | Peran sebagai rujukan (04 §2.5, KONSEP-13) | ada |

**Jumlahnya:**
- ada: 20;
- sengaja beda: 2 (K14, K20);
- cara lain: 1 (K21);
- perlu keputusan: 1 (K15);
- **hilang: 0.**

**Penghalang: tidak ada.** K15 bukan penghalang, karena teksnya tidak bisa
dibaca dua cara. Tetapi K15 menyentuh alamat, dan alamat permanen, jadi
pemilik harus memutuskannya sebelum v0.1 dikunci (§6.2).

### Yang terlihat dari 7.2

1. **Tidak ada kemampuan prototipe yang hilang.** Hampir semuanya punya
   padanan langsung, karena dasar prototipe, yaitu log yang hanya bertambah,
   dua jam waktu, versi beku, dan contoh sebagai kontrak, memang yang
   dibakukan standar.
2. **Dua perbedaan yang disengaja.**
   - K14: dua dari empat arti tanggal di prototipe ternyata sudah bagian
     fakta itu sendiri.
   - K20: standar lebih ketat. Prototipe membiarkan sebagian kolom kosong
     dengan tanda "menunggu", sedangkan standar menolak memasang modulnya.
     Kedua cara sama-sama tidak diam-diam memberi hasil salah.
3. **Ada satu hal yang dikerjakan prototipe lebih baik: satu bahasa untuk
   nama.** Prototipe menetapkan nama dalam bahasa Inggris supaya setiap
   modul terbaca oleh siapa pun. Standar tidak menetapkannya, padahal nama
   adalah bagian alamat, dan alamat permanen.

## 5. Hasil 7.3: masuk akal sebagai satu kesatuan

Ada dua pembacaan:
- pembacaan sendiri atas seluruh dokumen normatif;
- satu pembacaan pembanding oleh sub-agent yang hanya membaca `00`, `01`,
  `bentuk/`, `lampiran/`, dan `isi/`, tanpa `keputusan/`, `uji/`, dan
  program. Pembacaan ini menghasilkan 15 temuan.

Setiap temuan disaring dengan H1 sampai H4, lalu dicocokkan dengan teks dan
penghitung acuan.

### 5.1 Ukuran

- Dokumen normatif sekitar 4.950 baris, dengan 212 aturan: 191 di bentuk
  dan 21 di tata tulis. `06-aturan-hitung` adalah yang terbesar, 989 baris
  dan 54 aturan yang berlaku.
- Inti hitung sekitar 30 operasi dalam tiga tingkat. Setiap aturan pasti
  selesai, tidak mengubah apa pun, dan tidak membaca "sekarang". Jadi inti
  hitung bukan bahasa pemrograman umum.
- Ukurannya sepadan dengan isinya. Yang perlu dicatat: temuan terberat ada
  di bagian yang paling ringkas, yaitu cara membaca fakta (01 §2.5).

### 5.2 Jangkauan perubahan

Perubahan sehari-hari hanya menyentuh isi:

| Perubahan | Yang berubah | Bukti |
|---|---|---|
| Domain baru | Modul | 12 domain di uji kertas, kasus 17 |
| Cara hitung baru, misalnya bulat ke genap | Pustaka hitung | 0045 |
| Mata uang atau satuan baru | Daftar kode | 0050 |
| Konsep bersama baru | Kamus, lewat aturan masuk kamus | `isi/README.md` §3 |
| Pilihan baru di daftar terbuka | Modul penambah | Kasus 16 |
| Aturan hitung diperbaiki | Versi baru, dengan contoh sebagai kontrak | Kasus 15 |
| Pindah kasir atau pembuat modul | Modul baru dengan konsep induk bersama | Kasus 18 |

Bentuk hanya berubah untuk kebutuhan yang sudah tercatat di pertanyaan
terbuka, misalnya hubungan "bagian dari" atau identitas lintas organisasi.
Semuanya bisa ditambahkan tanpa merusak yang ada (P4).

### 5.3 Temuan

| No | Temuan | Dari | Putusan |
|---|---|---|---|
| T1 | Koreksi atas penggantian, misalnya salah ketik pada harga baru, membuat harga lama dan harga koreksi berlaku bersama. Penghitung acuan: "2 nilai, padahal sifatnya satu nilai" | pembanding | **P1** |
| T2 | Perubahan di tengah riwayat yang baru diketahui belakangan, misalnya tarif Juni yang baru dicatat sesudah tarif November, membuat dua nilai berlaku bersama. Penghitung acuan: sama dengan T1 | pembanding | **P2** |
| T3 | Waktu berlaku sebuah penarikan atau penghitaman tidak punya arti. Padahal syarat dibaca "pada waktu berlaku yang dinyatakan aksi" | pembanding | **P3** |
| T4 | KONSEP-6 dan NILAI-16 tidak menyebut pada waktu berlaku mana jenis sebuah hal dibaca | keduanya | **P4** |
| T5 | `selisih` dan `lama` dalam bulan: arti "bulan kalender yang utuh" tidak pasti, misalnya untuk 31 Jan sampai 28 Feb | pembanding | **P5** |
| T6 | `deret` dengan langkah bulan tidak menyebut titik pijak langkahnya, dan apakah potongan terakhir dipotong | pembanding | **P6** |
| T7 | Pemecah seri belum tuntas untuk hal dengan dua fakta jenis, untuk urutan identitas nyata, dan untuk alasan pertama dalam kumpulan sumbangan | keduanya | **P7** |
| T8 | HITUNG-8 melarang kumpulan menjadi nilai sifat hitungan, padahal sifat hitungan boleh banyak nilainya (lampiran A §2.8) | pembanding | **P8** |
| T9 | Hasil kali satuan yang besarannya sama tetapi kodenya beda, misalnya `IDR/hari × jam` | pembanding | **P9** |
| T10 | Syarat yang hasilnya kosong, bukan ya dan bukan tidak | pembanding | **P10** |
| T11 | Contoh di 01 §4 membaca "per 6 Oktober" sebagai akhir hari, sedangkan NILAI-10 membacanya sebagai awal hari | pembanding | R3 |
| T12 | Modul `uniti/*` berversi v0, padahal UBAH-2 memulai nomor dari 1 dan UBAH-4 melarang merujuk draf | keduanya | R2 |
| T13 | Contoh lampiran A §4 memakai `sifat barang` sendiri, padahal kamus juga punya `barang`. Menurut TULIS-9 alamat lengkap wajib dipakai | keduanya | R4 |
| T14 | Menarik sebuah koreksi tidak mengembalikan nilai lama | pembanding | Tidak. Langkah 2 di 01 §2.5 jelas, dan yang benar dinyatakan kembali (FAKTA-13) |
| T15 | Syarat di langkah 2 dibaca untuk semua hal dari konsepnya | pembanding | Tidak. Hal yang hasilnya tidak berubah boleh dilewati (0047). Biayanya diukur di sistem pertama (S6) |
| T16 | Dua modul yang dipasang bisa mengunci versi berbeda dari modul yang sama | pembanding | S7 |
| T17 | Rujukan ke `09-kepemilikan`, yang tidak ada di v0.1 | sendiri | R1 |
| T18 | 00 §7 menyebut uji kesesuaian disusun sesudah bagian A stabil, padahal menurut 0052 disusun di tahap 8 | sendiri | R5 |

Pembanding menemukan 13 hal yang tidak terlihat dalam tujuh tahap
penulisan. Dua temuan terberat, P1 dan P2, dibuktikan dengan dua contoh di
penghitung acuan. Contoh itu kini ada di `uji/acuan/kasus/19-membaca-fakta.md`.

## 6. Penghalang dan keputusan sebelum dikunci

| No | Langkah | Penghalang | Golongan | Bagian | Penghitung acuan | Perbaikan |
|---|---|---|---|---|---|---|
| — | 7.1 | Tidak ada | — | — | — | — |
| — | 7.2 | Tidak ada | — | — | — | — |
| P1 | 7.3 | Koreksi atas penggantian | H1 | **fakta** (01 §2.5) | Membaca dua nilai | 0053 |
| P2 | 7.3 | Perubahan di tengah riwayat | H1 | **fakta** (01 §2.5, FAKTA-14) | Membaca dua nilai | 0053 |
| P3 | 7.3 | Waktu berlaku penarikan dan penghitaman | H1 | **fakta** (FAKTA-1), syarat (06 §2.12) | Tidak diatur | 0053 |
| P4 | 7.3 | Waktu pemeriksaan jenis | H1 | konsep (KONSEP-6), nilai (NILAI-16) | Sudah memilih: waktu berlaku fakta itu | 0054 |
| P5 | 7.3 | Selisih dalam bulan | H1 | hitung (06 §2.7) | Sudah memilih: n terbesar dengan a + n bulan ≤ b | 0054 |
| P6 | 7.3 | `deret` dengan langkah bulan | H1 | hitung (06 §2.5) | Sudah memilih: dari awal rentang, potongan terakhir dipotong | 0054 |
| P7 | 7.3 | Pemecah seri | H1 | hitung (06 §2.6) | Sebagian: mengambil fakta jenis yang tersimpan lebih dulu | 0054 |
| P8 | 7.3 | Sifat hitungan banyak nilai | H4 | hitung (HITUNG-8), lampiran A §2.8 | Sudah memilih: kumpulan nilai | 0054 |
| P9 | 7.3 | Kali satuan berbeda kode | H1 | hitung (06 §2.8) | Belum diperiksa | 0054 |
| P10 | 7.3 | Syarat yang hasilnya kosong | H1 | hitung (06 §2.12) | Belum diperiksa | 0054 |

**Rem darurat berlaku.** Ada sepuluh penghalang, lebih dari lima, dan tiga di
antaranya di fakta. Menurut 0052 butir 2, uji dihentikan, dan dasarnya
dievaluasi, bukan ditambal. Pemilik lalu meminta perbaikan dasar, dengan
syarat setiap penghalang dianalisis ulang dulu (§6.4).

### 6.1 Evaluasi dasar

Penghalangnya terbagi dua kelompok, dengan sebab yang berbeda.

**Kelompok A: cara membaca fakta (P1, P2, P3).** Ini **kesalahan desain**,
bukan kekurangan kemampuan.
- 01 §2.5 menentukan bahwa sebuah fakta berhenti berlaku hanya bila ada
  fakta lain yang **menunjuknya** sebagai sasaran.
- Selama riwayat dicatat berurutan, cara ini benar. Begitu riwayatnya
  dibetulkan, tunjukannya tidak lagi menggambarkan urutan waktu, dan dua
  nilai bisa berlaku bersama.
- Yang tidak salah: bagian-bagian fakta, enam ragam, dua waktu, dan aturan
  bahwa fakta tidak pernah diubah. Yang salah hanya cara membacanya.

Arah perbaikannya:
- untuk sifat yang satu nilainya, nilai pada *T* adalah fakta tersisa yang
  waktu berlakunya paling akhir, tetapi tidak lewat dari *T*. Pengakhiran
  menjadi "tidak ada nilai sejak saat itu" di garis waktu yang sama;
- koreksi mengambil tempat sasarannya sepenuhnya;
- penarikan dan penghitaman memakai waktu berlaku sasarannya.

Dengan cara ini, T1 dan T2 terbaca benar, dan contoh 0044 tetap sama.
Sasaran pada penggantian tetap ada, karena dibutuhkan sifat yang banyak
nilainya. Arah ini harus dibuktikan dulu: semua contoh lama dijalankan
ulang di penghitung acuan, bersama contoh baru untuk T1 sampai T3.

**Kelompok B: pilihan yang hanya ada di program (P4 sampai P10).** Ini
bukan kesalahan dasar.
- Lima dari tujuh sudah dipilih penghitung acuan saat menutup celah, tetapi
  pilihannya tidak pernah ditulis ke teks. Sebagian sengaja ditunda lewat
  gerbang 0046.
- Perbaikannya menulis pilihan itu ke teks, satu atau dua kalimat masing-
  masing, beserta contohnya. Tidak ada kemampuan baru.

### 6.2 Keputusan pemilik sebelum dikunci

Dua hal ini bukan penghalang, tetapi harus diputuskan sebelum v0.1 dikunci,
karena keduanya menyentuh alamat yang permanen:

1. **‹akar›.** Sudah tercatat (`02` §8, kajian ekosistem C1). Diputuskan di
   tahap 8.
2. **Bahasa nama dan kata yang dibaca mesin** (K15, lampiran A §8 pertanyaan
   2). Tahap 8 menerjemahkan teks ke bahasa Inggris, tetapi ada nama yang
   tidak bisa sekadar diterjemahkan, karena menjadi bagian alamat atau
   dibaca mesin:
   - alamat hubungan, misalnya `standar/jenis_dari`;
   - pilihan bentuk, misalnya arah `bertambah` dan `posisi`;
   - alamat kamus dan pustaka, misalnya `uniti/pihak/Orang` dan
     `uniti/hitung/...`;
   - kata kunci notasi acuan, misalnya `semua`, `jumlah`, dan `jika`.

   Alamat dan pilihan bentuk tidak bisa diubah sesudah ada fakta yang
   mencatatnya. Kata kunci notasi berbeda: notasi kedua dengan arti yang sama
   boleh ditambahkan kapan saja.

### 6.3 Dirapikan saat dikunci (usulan)

Bukan penghalang, dan tidak mengubah arti. Dikerjakan bersama terjemahan di
tahap 8. Daftarnya tertutup:

- **R1.** Sudah dikerjakan (0055). Rujukan ke `09-kepemilikan` diganti
  menjadi "diatur di v0.2" (0048).
- **R2.** Sudah dikerjakan (0055). Modul `uniti/*` dibekukan sebagai v1, dan
  rujukan `@v0` di kasus diganti.
- **R3.** Contoh di 01 §4 menyebut jamnya: "per 6 Oktober pukul 12.00".
  Sudah dikerjakan bersama 0053, karena 01 sedang diubah.
- **R4.** Sudah dikerjakan (0055). Contoh lampiran A §4 memakai `barang` dari
  kamus. Kata "lalu" di lampiran A §2.5 dihapus, supaya tidak terbaca sebagai
  urutan pencarian.
- **R5.** Sudah dikerjakan (0055). 00 §7 mengikuti 0052: uji kesesuaian
  disusun di tahap 8.

### 6.4 Perbaikan dasar

Setiap penghalang dianalisis ulang dengan tiga pertanyaan: apakah masalahnya
nyata, apakah perlu diperbaiki sebelum dikunci, dan apakah perbaikannya
benar-benar menyelesaikannya. Buktinya contoh yang bisa dijalankan. Contoh
baru dijalankan dengan program sebelum perbaikan, dan harus gagal di sana;
bila tidak gagal, contohnya tidak membuktikan apa pun.

| No | Nyata? | Perbaikan | Bukti |
|---|---|---|---|
| P1 | Ya. Dua nilai sekaligus, juga untuk sifat yang banyak nilainya | Koreksi mengambil tempat sasarannya sepenuhnya | Kasus 19: 2 contoh gagal dengan program lama |
| P2 | Ya. Cara menulis yang wajar menghasilkan dua nilai, dan tidak ditolak | Sifat yang satu nilainya dibaca sebagai garis waktu | Kasus 19: 3 contoh, 1 gagal dengan program lama |
| P3 | Ya, tetapi masalahnya bukan waktu berlaku penarikan. Koreksi yang menggeser tanggal diterima walaupun stok menjadi negatif | Waktu yang disentuh aksi termasuk waktu berlaku sasarannya | Kasus 19: 2 contoh gagal dengan program lama |
| P4 | Ya, celah teks. Ditemukan juga: KONSEP-6 diperiksa untuk penarikan, sehingga catatan yang salah tidak bisa ditarik seluruhnya | Hanya untuk fakta yang menyatakan nilai, pada waktu berlakunya | Kasus 19: 3 contoh, 1 gagal dengan program lama |
| P5, P6 | Ya, celah teks. Program sudah memilih | Pilihannya ditulis | Kasus 20: 5 contoh |
| P7 | Ya. Untuk sumbangan, program memberi alasan menurut urutan pemasangan modul | Alasan yang paling atas di tabel 06 §2.9 | Kasus 20, dan satu uji yang gagal dengan program lama |
| P8 | Ya, pertentangan teks. Program sudah memilih | Pilihannya ditulis | Kasus 20: 3 contoh |
| P9 | Ya. Program menganggap IDR·jam/hari sebagai uang | Kode yang berbeda tidak saling meniadakan | Satu uji yang gagal dengan program lama |
| P10 | Ya, celah teks. Program sudah memilih | Pilihannya ditulis | Kasus 20: 2 contoh |

Yang diputuskan dengan sengaja:

- **Garis waktu, bukan aturan tolak.** P2 sebenarnya bisa ditulis benar
  dengan aturan lama, dengan mengakhiri lalu mengganti kembali. Cara itu
  ditolak, karena tidak wajar dan butuh aturan tolak baru (0053).
- **Arah di §6.1 diubah untuk P3.** Waktu berlaku penarikan tidak dibaca sama
  sekali, jadi tidak perlu diwajibkan. Yang menutup masalahnya adalah waktu
  berlaku sasaran.
- **Tidak ada kemampuan baru.** Semua perubahan memperjelas atau membetulkan
  cara membaca yang sudah ada.

Temuan sampingan: penghitung acuan belum memeriksa FAKTA-10, dan kasus 14
memakai penggantian padahal seharusnya koreksi. Keduanya dibetulkan (0054).
Hasil kasus 14 tidak berubah.

**Pembacaan pemastian.** Sesudah perbaikan, sub-agent kedua hanya membaca
bagian yang berubah, tanpa `keputusan/`, `uji/`, dan program. Ia menemukan
tujuh hal. Disaring dengan H1 sampai H4:

| Temuan | Putusan |
|---|---|
| Waktu sasaran **penggantian** ikut disentuh, jadi perubahan harga biasa membaca syarat lagi sejak harga pertama dicatat (H3) | Nyata, dari rumusan pertama perbaikan ini. Hanya koreksi, penarikan, dan penghitaman yang menambah waktu sasarannya |
| Rumusan baru FAKTA-14 melarang koreksi yang memajukan tanggal, padahal FAKTA-10 memintanya (H4) | Nyata, dari perbaikan ini. Penggantian menyasar nilai yang berlaku; koreksi menyasar fakta yang salah |
| Kumpulan tanpa anggota atau kosong, untuk hal yang tidak tergolong ke konsepnya (H4) | Celah teks. HITUNG-54 didahulukan, seperti program |
| Syarat dibaca untuk hal yang pada waktu itu belum tergolong ke konsepnya; KONSEP-6 untuk hal tanpa jenis (H1) | Celah teks. Ditulis seperti program: syarat hanya untuk hal yang tergolong, dan hal tanpa jenis tidak punya sifat |
| `selisih` mundur, dan `a + n bulan` untuk *n* > 1 (H1) | Celah teks. Ditulis seperti program: cermin, dan digeser langsung |
| Koreksi atas waktu lama yang dulu belum punya sifat wajib ditolak KONSEP-18 (H2) | Sebagian hilang bersama temuan pertama. Sisanya sudah ada sebelum perbaikan: S10 |
| Pemecah seri untuk fakta jenis yang dikoreksi (H1) | Bukan penghalang. Yang dipakai fakta jenis yang berlaku, yaitu koreksinya |

Ini putaran kedua untuk P2 sampai P5 dan P8, jadi putaran terakhir menurut
0052. Tiga contoh baru menguncinya: dua gagal dengan program sebelum
perbaikan, dan satu gagal dengan rumusan pertama perbaikan ini.

Seluruhnya 174 uji lulus, termasuk semua contoh di kasus dan isi.

## 7. Sesudah v0.1

Temuan yang bukan penghalang. Satu baris, tanpa analisis.

- **S1** (7.1, M4). Konsep bersama untuk satu domain, misalnya Sewa, belum
  punya tempat resmi, karena aturan masuk kamus mensyaratkan dua domain.
  Siapa yang memegang modul bersama per domain adalah urusan tata kelola
  (v0.2).
- **S2** (7.1, kasus 18). Melepas modul yang faktanya masih ada membuat
  fakta itu tidak lagi tergolong ke induknya (HUBUNGAN-5). Belum ada aturan
  apakah pelepasan ditolak atau diberi peringatan. Bersama pertanyaan kapan
  modul dipasang (06 §8), v0.2.
- **S3** (7.1, M8). Satu kejadian yang dicatat di dua modul tetap terhitung
  dua kali (0031). Ini masalah data, dan mungkin perlu pedoman di kamus.
- **S4** (7.2, K20). Pemasangan sebagian: modul yang satu aturannya di atas
  tingkat implementasi ditolak seluruhnya (08 §2.9). Prototipe menandai
  kolomnya "menunggu". Ditimbang lagi sesudah sistem pertama berjalan.
- **S5** (7.2, K14). Pedoman di kamus untuk menulis arti tanggal: kapan
  sebuah tanggal sebaiknya menjadi waktu berlaku, dan kapan menjadi sifat.
- **S6** (7.3, T15). Biaya pemeriksaan syarat di 06 §2.12 langkah 2 diukur
  di sistem pertama.
- **S7** (7.3, T16). Dua modul yang dipasang mengunci versi berbeda dari
  modul yang sama. Diatur bersama `09-kepemilikan`, v0.2.
- **S8** (7.3, perbaikan). Penghitaman atas nilai yang dibaca sebuah syarat
  membuat syarat itu tidak dapat dihitung, sehingga penghitamannya ditolak.
  Ditimbang bersama penghitaman, yang masih [sementara].
- **S9** (7.3, perbaikan). Penghitung acuan mungkin belum mengurutkan anggota
  rujukan yang banyak nilainya dengan pemecah seri (HITUNG-52). Teksnya
  jelas; yang perlu diperiksa hanya programnya.
- **S10** (7.3, pemastian). Sifat yang menjadi wajib di versi baru membuat
  koreksi atas waktu sebelum sifat itu dicatat ditolak KONSEP-18. Syarat punya
  pengecualian untuk pelanggaran lama (06 §2.12 langkah 4), sifat wajib
  belum. Bersama pertanyaan 04 §8 nomor 3.

## 8. Kesimpulan

1. **Standar menyelesaikan masalah prototipe** (7.1). Dari 14 masalah,
   12 selesai: 7 dijawab, 3 dijawab bila pembuat modul memakai konsep
   bersama, dan 2 hilang karena jalannya lain. Satu sebagian, dan satu
   ditunda ke v0.2.
   Tidak ada penghalang.
2. **Tidak ada yang hilang** (7.2). Dari 24 hal yang bekerja di prototipe,
   20 ada, 3 dipenuhi dengan cara lain yang disengaja, dan satu, bahasa nama,
   menunggu keputusan pemilik.
3. **Masuk akal sebagai satu kesatuan** (7.3), sesudah satu perbaikan dasar.
   Rem darurat berlaku sekali, karena cara membaca fakta yang dibetulkan
   salah rancang (0053). Bagian lain dari fakta tetap: enam ragam, dua waktu,
   dan fakta yang tidak pernah diubah. Tujuh penghalang lain hanya pilihan
   yang belum tertulis (0054).
4. **Ukurannya tidak melebar.** Tidak ada kemampuan baru. Inti hitung tetap
   sekitar 30 operasi, dan perubahan sehari-hari tetap hanya menyentuh isi
   (§5.2).
5. **Yang tersisa** sebelum dikunci: keputusan pemilik di §6.2, dan
   perapian R1, R2, R4, dan R5 di §6.3. Semuanya dikerjakan di tahap 8.
   Temuan S1 sampai S10 menunggu sesudah v0.1.

Tahap 7 selesai. Menurut 0052, langkah berikutnya tahap 8: kunci,
terjemahkan, dan kemas.
