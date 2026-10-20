# Penghitung acuan

Status: langkah 6 dari 6 selesai, ditambah uji tahap 5 (keputusan 0049) dan isi tahap 6 (keputusan 0050 dan 0051); A18, A30, dan A31 ditetapkan di keputusan 0047; temuan A1 s.d. A20 ditetapkan di keputusan 0044, kecuali A18; program mengikuti keputusan 0045; temuan yang belum diputuskan digolongkan menurut keputusan 0046

Program kecil yang menjalankan aturan hitung **persis** menurut
[`bentuk/06-aturan-hitung.md`](../../bentuk/06-aturan-hitung.md), membaca
aturan dan contoh dalam notasi acuan
([`lampiran/A-tata-tulis.md`](../../lampiran/A-tata-tulis.md)), dan memeriksa
contoh menurut [`bentuk/08-bukti.md`](../../bentuk/08-bukti.md).

Seperti uji lainnya, penghitung acuan **bukan bagian dari standar**. Bila
program ini dan standar berbeda, yang benar adalah standar.

## Tujuan

1. Membuktikan bahwa teks standar cukup jelas untuk dijalankan mesin.
2. Membuktikan angka di uji kertas dengan mesin, termasuk titik batas yang
   belum teruji ([`periksa/01-hitung.md`](../periksa/01-hitung.md) §5).
3. Menjadi pembanding untuk implementasi kedua.

Kecepatan bukan tujuan.

## Cara kerja

- **Python 3, tanpa pustaka tambahan.** Angka dihitung dengan pecahan pasti
  (`fractions.Fraction`).
- **Tidak menebak.** Keadaan yang artinya belum ditetapkan standar
  menimbulkan `BelumDiatur`. Penghitung berhenti, dan keadaan itu dicatat
  sebagai temuan di bawah. Usulan untuk sebuah temuan boleh dijalankan
  sementara supaya hasilnya terlihat, dan ditandai begitu di program dan di
  daftar temuan, sampai diputuskan di standar.
- **Tidak setiap temuan mengubah standar.** Temuan boleh mengubah bentuk
  hanya bila muncul dari kasus dan tentang bentuk. Yang lain menjadi isi,
  perbaikan contoh, atau ditunda ([`keputusan/0046`](../../keputusan/0046-gerbang-temuan.md)).
- **Tiga macam kegagalan dibedakan:** tidak dapat dihitung (hasil yang sah
  menurut 06 §2.9), belum diatur (celah di standar), dan kesalahan tulisan
  (aturan atau contoh yang ditulis salah).
- Setiap bagian program menunjuk aturan yang dijalankannya, misalnya
  `HITUNG-23`.
- Tidak ada pemanggilan model AI.

## Menjalankan

Dari folder ini, semua uji:

```
python -I -m unittest discover -t . -p "uji_*.py"
```

Menjalankan contoh di sebuah berkas kasus, dengan laporan per contoh:

```
python -m program.contoh kasus/00-contoh-bentuk.md
```

Berkas kasus yang memakai isi, yaitu pustaka hitung atau daftar kode,
dijalankan bersama berkasnya:
`python -m program.contoh ../../isi/hitung.md ../../isi/daftar-kode.md kasus/….md`.

Setiap contoh dilaporkan dengan salah satu status: **lulus**, **gagal**
(hasilnya berbeda dengan yang diharapkan), **belum diatur** (bergantung pada
temuan di bawah), **kesalahan tulisan**, atau **diganti** (BUKTI-21).

## Susunan

| Berkas | Isinya | Langkah |
|---|---|---|
| `program/nilai.py` | Angka pasti dan satuan, waktu, rentang, rekaman, kumpulan, kosong, tidak dapat dihitung | 2 |
| `program/operasi.py` | Operasi inti di 06 §2.5 yang tidak membaca fakta | 2 |
| `program/baca.py` | Pembaca notasi acuan: baris, token, ungkapan, modul, kartu, aturan, contoh | 3 |
| `program/susunan.py` | Modul yang dipakai, dan pencarian nama singkat dan alamat lengkap | 3 |
| `program/hitung.py` | Penilai: fakta pada (*T*, *D*) dengan keenam ragam, `semua`, `pada`, `riwayat`, `lipat`, rekursi, sumbangan, pemeriksaan hasil sifat hitungan | 3 |
| `program/syarat.py` | Pemeriksaan aksi oleh aturan bentuk dan syarat: terima atau tolak | 3 dan 6 |
| `program/contoh.py` | Menjalankan contoh dan membandingkan hasil persis | 3 |
| `program/versi.py` | Membandingkan dua versi sebuah modul: tambah, ubah, alamat yang hilang, arti yang berubah, sifat yang menjadi wajib, dan perilaku berubah | tahap 5 |
| `program/lengkap.py` | Memeriksa bentuk lengkap: bagian kartu yang wajib, dan aturan yang masih ditulis ringkas (TULIS-17) | tahap 6 |
| `operasi/` | Uji kecil per aturan HITUNG dan TULIS, termasuk titik batas, uji pustaka hitung, uji pembanding versi dan jembatan, dan uji isi | 2, 3, tahap 5, dan tahap 6 |
| [`isi/`](../../isi/README.md) | Pustaka hitung dengan 7 contoh, daftar kode, dan kamus pertama. Selalu terbaca bersama kasus. Pustaka hitung dulu drafnya di `pustaka/` | 3 dan tahap 6 |
| `kasus/00-contoh-bentuk.md` | Contoh dari `06` §4, `08` §4, dan lampiran A §4 | 3 |
| `kasus/01-keuangan.md` s.d. `13-di-luar-hitungan.md` | 38 kasus uji kertas dari 12 domain, ditulis ulang dalam notasi acuan dengan inti dan pustaka hitung, satu modul per kasus | 4 |
| `kasus/14-syarat-mundur.md` | Syarat dengan koreksi mundur, dan syarat yang membaca aksi | 6 |
| `kasus/15-perubahan.md`, `kasus/16-hubungan.md` | Versi baru, pemakai yang pindah versi, perilaku berubah, dan laporan gabungan lintas modul | tahap 5 ([`uji/02-lintas-domain.md`](../02-lintas-domain.md)) |
| `kasus/17-kamus.md` | Kamus pertama dipakai toko penyewaan dan sekolah | tahap 6 ([`isi/README.md`](../../isi/README.md)) |
| `kasus/18-tukar-modul.md` | Toko pindah kasir: sewa lama dan baru dihitung bersama, dan sewa lama dikembalikan lewat kasir baru | tahap 7, 7.1 ([`03-uji-singkat.md`](../03-uji-singkat.md)) |
| `kasus/19-membaca-fakta.md` | Riwayat yang dibetulkan: koreksi atas penggantian, perubahan yang baru diketahui belakangan, koreksi yang menggeser tanggal, dan penarikan | tahap 7, 7.3 ([keputusan 0053](../../keputusan/0053-membaca-fakta-yang-dibetulkan.md)) |
| `kasus/20-pilihan-tertulis.md` | Bulan kalender, `deret`, hal dengan dua jenis, sifat yang banyak nilainya, dan syarat yang hasilnya kosong | tahap 7, 7.3 ([keputusan 0054](../../keputusan/0054-pilihan-acuan-ke-teks.md)) |
| `kasus/uji_kasus.py` | Setiap contoh di kasus dan isi lulus, dan gagal bila hasil yang diharapkannya diubah | 3 |
| `percobaan/` | Inti hitung dan pustaka hitung, yang menjadi dasar keputusan 0045, dengan operasi lama sebagai pembanding. Dijalankan terpisah: `python -m percobaan.inti` | — |

## Langkah

| Langkah | Isinya | Status |
|---|---|---|
| 1 | Tata tulis: `lampiran/A-tata-tulis.md` | selesai |
| 2 | Nilai dan operasi, dengan uji kecil | selesai: 79 uji lulus |
| 3 | Pembaca dan penilai; contoh di `08` §4 | selesai: 16 contoh lulus, 128 uji lulus sesudah usulan temuan dijalankan. Sesudah keputusan 0045: 23 contoh dan 143 uji lulus |
| 4 | 38 kasus uji kertas dalam notasi acuan | selesai: 86 contoh lulus. Seluruhnya 109 contoh dan 145 uji lulus |
| 5 | Contoh batas tambahan | selesai: 10 contoh batas lulus. Seluruhnya 119 contoh dan 145 uji lulus |
| 6 | Syarat dan perubahan mundur | selesai: 6 contoh lulus sesudah usulan A18 dan A31 dijalankan, lalu ditetapkan di keputusan 0047. Seluruhnya 125 contoh dan 145 uji lulus |

Di langkah 3, contoh yang di dokumen bentuk hanya diceritakan ditulis utuh:
contoh terima `bersambung_tanpa_bentrok`, contoh tolak dan terima untuk
`disetujui_bila_besar`, dan contoh klinik yang tidak dapat dihitung. Setiap
contoh dijalankan sekali lagi dengan hasil yang sengaja diubah, dan wajib
gagal, supaya lulusnya bermakna.

Yang belum dijalankan penghitung: laporan arah sebelum aturan dibekukan
(HITUNG-31), tingkat sebuah aturan (HITUNG-11), dan pemeriksaan kartu yang
tidak memengaruhi hasil, seperti label wajib. Semuanya pemeriksaan sebelum
pembekuan, bukan hitungan.

Di langkah 4, ke-38 kasus uji kertas ditulis ulang di `kasus/01-keuangan.md`
sampai `kasus/13-di-luar-hitungan.md`, satu modul per kasus, dengan inti dan
pustaka hitung: 86 contoh. Hasil yang diharapkan diambil dari uji kertas.
Semuanya lulus, dan tidak ada kasus yang tidak bisa ditulis.

Yang berbeda dari tulisan uji kertas, karena tulisannya tidak sesuai standar
atau karena keputusan 0045:

| Kasus | Di uji kertas | Di sini |
|---|---|---|
| K1 | Penerimaan dan pengeluaran sama-sama `jumlah`, dengan arah berbeda | Dua sifat, karena arah ditulis di kartu sifat |
| K3 | Setiap baris punya debit dan kredit. Yang tidak diisi kosong, dan kosong yang dijumlahkan tidak dapat dihitung | Setiap baris punya sisi dan jumlah |
| P2 | `m.jenis` untuk masuk atau keluar | `m.macam`, karena `jenis` adalah sifat dasar |
| S4, G2 | Lama waktu dibandingkan dan dikali dengan angka tanpa satuan | `÷ 1 hari`, `8 jam`, dan tarif bersatuan |
| O1 | `u.induk_unit = ini`, padahal induk unit teratas kosong | `ada(u.induk_unit) dan …` (A32) |
| O3 | Pasangan `(draf, diajukan)` | Rekaman `{dari: draf, ke: diajukan}` |
| K4, K5, K6, G3, J1, J2, C2, E1, E3, X1 | Operasi lama dengan argumen bernama dan pengikat, misalnya `bulatkan(n, ke: 1 IDR, cara: biasa)` | Bantu pustaka: `bulatkan(n, 1 IDR, biasa)`, `median(tiap(k, x: …))` |

P3, J3, R1, E1, dan E3 di uji kertas hanya diceritakan; di sini aturannya
ditulis utuh. Kasus P1 tanpa modul sewa tidak bisa memuat fakta sewa, karena
konsep dari modul yang tidak dipasang tidak bisa disebut.

**Tingkat berubah karena pustaka.** Tingkat dihitung dari operasi di dalam
bantu pustaka (HITUNG-11), dan `bagi_habis`, `menurut_anggota`, serta `median`
memakai `lipat`. Karena itu K4, K5, K6, dan C2 kini tingkat 2, bukan 1 seperti
di uji kertas: 22 kasus tingkat 1, 9 tingkat 2, dan 3 tingkat 3. Keputusan
0045 baru menyebut ini untuk `median` dan `persentil`. Tingkat ini dihitung
dengan membaca aturannya, karena penghitung belum menghitung tingkat.

**Dua kesalahan program, ditemukan kasus.**

- `terbesar(0, h.jam − 8 jam)` menghasilkan 0 tanpa satuan, padahal nol tanpa
  satuan mengikuti satuan angka yang dipakai bersamanya (06 §2.8). Sesudah
  dikali upah per jam, nol itu menjadi 0 IDR/jam, yang tidak bisa dijumlahkan
  dengan IDR (G2). Kini `terkecil` dan `terbesar` memberi nol itu satuannya.
- Sejak argumen bantu dihitung hanya bila dipakai (keputusan 0045), argumen itu
  dihitung di dalam bantu yang menerimanya. Akibatnya
  `kalikan(b.komponen.bahan_dasar, …)`, yang lewat rekursi memanggil `kalikan`
  lagi, terbaca sebagai bantu yang memakai dirinya sendiri (HITUNG-12),
  padahal argumen itu milik pemanggilnya (M1). Kini argumen dihitung dengan
  tumpukan aturan pemanggilnya.

Di langkah 5, kelima titik batas dari laporan pemeriksaan
([`periksa/01-hitung.md`](../periksa/01-hitung.md) §5), yang sudah diuji
sebagai uji kecil di langkah 2, ditulis sebagai contoh lengkap di berkas
kasusnya. Langkah ini sengaja dibatasi pada kelima titik itu.

| Titik batas | Kasus | Contoh | Hasil |
|---|---|---|---|
| Pecahan sama di `bagi_habis` | K5 | `seri_sisa_ke_yang_lebih_dulu`, `seri_yang_lain_tanpa_sisa` | Sisa 1 rupiah ke departemen yang lebih dulu berlaku (06 §2.6), bukan menurut nama |
| Median untuk banyak data genap | C2 | `median_enam_kunjungan` | 22,5 menit |
| Tepat setengah | E3 | `hadir_77_dari_80` | 96,25% menjadi 96,3%. Pembulatan ke genap akan memberi 96,2% |
| Hari batas rentang | P1, R1 | `tersedia_hari_mulai_sewa`, `tersedia_hari_selesai_sewa`, `saldo_sehari_sebelum_kedaluwarsa`, `saldo_hari_kedaluwarsa` | Tanggal awal termasuk, tanggal akhir tidak |
| Batas `≤` | O2 | `tepat_batas_tanpa_penyetuju`, `lewat_batas_tanpa_penyetuju` | 10.000.000 diterima, 10.000.001 ditolak |

Dua penyesuaian dari usulan pemeriksa. Pada E3, 0,125 dibulatkan ke 0,01
diganti 96,25% ke 0,1%, karena kasusnya membulatkan ke 0,1%; yang diuji sama:
tepat setengah dengan angka sebelumnya genap. Pada R1, poin Januari sudah
habis terpakai sebelum 15 Jan 2027, sehingga saldo pada tanggal itu tidak
berubah. Batasnya diuji pada kedaluwarsa poin Maret, 10 Mar 2027.

Semua contoh lulus tanpa mengubah program atau standar, dan tidak ada temuan
baru.

Di langkah 6, 06 §2.12 langkah 2 dan 3 diuji dengan enam contoh di
`kasus/14-syarat-mundur.md`. Dengan program sebelumnya, tiga contoh gagal:

| Contoh | Yang diharapkan | Program sebelumnya | Temuan |
|---|---|---|---|
| `koreksi_mundur_melanggar` | Penerimaan 1 Oktober dikoreksi, stok negatif pada penjualan 5 Oktober: ditolak pada 5 Oktober | Diterima, karena penjualan tidak disentuh koreksi, sehingga 5 Oktober tidak dibaca | A18 |
| `koreksi_jauh_di_masa_lalu` | Koreksi Januari, stok negatif pada penjualan ketiga sesudahnya: ditolak pada 20 September | Diterima, karena alasan yang sama | A18 |
| `kecil_sesudah_besar_yang_lama` | Pembelian kecil tanpa penyetuju diterima, walaupun ada pembelian besar yang lama | Ditolak oleh pembelian lama itu, karena syarat dibaca untuk setiap pembelian, dengan penyetuju aksi ini | A18 dan A31 |

Usulan yang dijalankan di `syarat.Pemeriksa._syarat`, lalu ditetapkan di [`keputusan/0047`](../../keputusan/0047-syarat-dan-perubahan-mundur.md):

- **Syarat yang membaca aksi** (`sebelum`, `aksi_ini`) adalah tentang aksi
  itu sendiri. Ia dibaca hanya untuk hal yang disentuh aksi, pada waktu
  berlaku aksi, dan sebelum aksi dianggap belum ada (A31).
- **Syarat lain** dibaca untuk setiap hal dari konsepnya, pada setiap waktu
  berlaku aksi dan setiap waktu berlaku fakta yang lebih kemudian (A18).
  Hal atau waktu yang hasilnya sama sebelum dan sesudah aksi tidak pernah
  menolak (langkah 3), jadi implementasi boleh melewatinya bila bisa
  membuktikan hasilnya sama.

Dengan usulan itu keenam contoh dan semua kasus lama lulus. Waktu tanpa
perubahan fakta tetap tidak dibaca; syarat untuk hari-hari seperti itu
ditulis dengan `deret`, seperti P4. Tidak ada temuan baru. Contoh penolakan
di 06 §2.12 juga diperbaiki (A30), dan contoh tolak P4 kini menyebut
waktunya.

## Temuan

Keadaan yang belum ditetapkan standar, ditemukan saat menulis program. A1
s.d. A14 dari langkah 2, A15 s.d. A20 dari langkah 3, A21 s.d. A27 sesudah
usulan dijalankan, A28 saat menulis keputusan 0044, A29 s.d. A32 dari
langkah 4.

**Gerbang temuan (2026-10-20).** Temuan yang belum diputuskan digolongkan
menurut [`keputusan/0046`](../../keputusan/0046-gerbang-temuan.md). Temuan boleh mengubah bentuk hanya
bila muncul dari kasus dan tentang bentuk. A18 dan A31 lolos, dan
diputuskan di langkah 6, bersama perbaikan contoh untuk A30. A22 s.d. A28
ditunda, karena tidak ada kasus yang membutuhkannya. A29 adalah isi, untuk
tahap 6, dan ditetapkan di
[`keputusan/0050`](../../keputusan/0050-daftar-kode.md) bersama daftar kode.
Golongannya juga ditulis di kolom "Program".

**Ditetapkan (2026-10-19).** Usulan A1 s.d. A20 lebih dulu dijalankan
sementara di program, supaya hasilnya terlihat sebelum diputuskan: 128 uji
dan 16 contoh tetap lulus. Sesudah itu semuanya ditetapkan di
[`keputusan/0044`](../../keputusan/0044-pelengkap-dari-penghitung-acuan.md),
kecuali A18. Kolom "Program" menyebut keadaan program sekarang:

- **ditetapkan**: program mengikuti aturan yang disebut.
- **belum diputuskan**: program memakai pilihan sendiri, tanpa `BelumDiatur`.
- **belum diatur**: program masih menimbulkan `BelumDiatur`.

**Keputusan 0045 (2026-10-19).** Sesudah 0044, sebagian temuan ternyata
bukan tentang tata bahasa hitung, tetapi tentang cara di dalam satu operasi.
Operasi seperti itu dikeluarkan dari daftar operasi menjadi pustaka hitung,
yaitu isi ([`keputusan/0045`](../../keputusan/0045-inti-dan-pustaka-hitung.md)).
Percobaannya ada di [`percobaan/`](percobaan/README.md).

Sesudah keputusan itu, program memakai inti, dan cara hitung lama dijalankan
dari pustaka hitung, kini [`isi/hitung.md`](../../isi/hitung.md). Uji untuk operasi lama kini
menguji bantu pustaka, dengan angka yang sama
([`operasi/uji_pustaka.py`](operasi/uji_pustaka.py)). Saat dipindahkan,
terlihat satu kekurangan di draf pustaka: `ubah_uang` tidak memeriksa satuan
kurs, sehingga 100 USD dengan kurs 16.200 tanpa satuan menjadi 1.620.000 USD.
Kini hasilnya tidak dapat dihitung bila satuannya bukan mata uang tujuan.

Satu akibat yang terlihat saat usulan dijalankan: di `plafon_belum_dicatat`,
waktu *D* pernah ditulis `20 Mar 2026`, sebelum klaimnya dicatat pukul 09.00.
Dulu contoh itu berhenti sebagai belum diatur; dengan A19 hasilnya kosong,
dan contoh gagal dengan jelas. *D* di contoh itu tetap `20 Mar 2026 12.00`.

| # | Temuan | Letak | Usulan | Program |
|---|---|---|---|---|
| A1 | `rata` atas kumpulan kosong punya dua macam alasan di 06 §2.9: contoh "bagi nol" adalah rata-rata nol siswa, padahal `rata` juga tercantum di "kumpulan kosong". Program memakai **kumpulan kosong** | `operasi.rata` | Ganti contoh "bagi nol", misalnya harga per unit untuk jumlah unit nol | ditetapkan: 06 §2.9 |
| A2 | `ke_atas` dan `ke_bawah` untuk angka negatif | `operasi.bulatkan` | `ke_atas` ke bilangan yang lebih besar, `ke_bawah` ke yang lebih kecil | ditetapkan: HITUNG-22, lalu isi pustaka (0045) |
| A3 | `bagi_habis` dengan total yang bukan kelipatan `ke`, misalnya 10,5 IDR dengan `ke: 1 IDR`: jumlah bagian tidak bisa tepat sama dengan total | `operasi.bagi_habis` | Tidak dapat dihitung, perlu dibulatkan | ditetapkan: HITUNG-23, lalu isi pustaka (0045) |
| A4 | Cara membulatkan `pangkat` yang bukan bilangan bulat ke ketelitian `ke` | `operasi.pangkat` | Dibulatkan biasa ke kelipatan `ke` | tidak berlaku lagi: pangkat pecahan keluar dari inti (0045) |
| A5 | `persentil` dengan `p` di luar 0 < p ≤ 1 | `operasi.persentil` | `p` wajib nilai tetap, sehingga diperiksa sebelum aturan dibekukan | ditetapkan: HITUNG-50, lalu isi pustaka (0045) |
| A6 | `rentang(a, b)` dengan `b` sebelum `a` | `operasi.rentang` | Tidak dapat dihitung, dengan macam alasan baru **waktu terbalik** | ditetapkan: 06 §2.5, macam alasan waktu terbalik |
| A7 | Menggeser tanggal kurang dari satu hari, menggeser saat dengan bulan, dan selisih dua saat dalam bulan | `operasi.geser`, `operasi.selisih` | Bulan dan tahun hanya untuk tanggal. Tanggal hanya digeser dengan hari utuh, minggu, bulan, dan tahun | ditetapkan: HITUNG-53 |
| A8 | Median dengan banyak data genap untuk nilai yang bukan angka, misalnya tanggal | `operasi.median` | `median` hanya untuk angka | ditetapkan: 06 §2.5, lalu isi pustaka (0045) |
| A9 | Sama dengan untuk kumpulan yang tidak berurutan | `operasi.sama` | Sama bila anggotanya sama, tanpa melihat urutan, seperti hasil banyak nilai di 08 §2.4 | ditetapkan: 06 §2.5 |
| A10 | Pemecah seri untuk anggota yang bukan hal di kumpulan tidak berurutan, misalnya hasil `kelompokkan` atau `sumbangan` | `operasi.urutkan`, `hitung.Penilai._urut_seri` | Tidak dapat dihitung, dengan macam alasan baru **urutan tidak tentu** | ditetapkan: HITUNG-18, diperbaiki di 0045 untuk anggota yang sama persis |
| A11 | Bila beberapa bagian tidak dapat dihitung dengan alasan berbeda, alasan mana yang dilaporkan. Contoh membandingkan macam alasan, jadi ini memengaruhi hasil contoh | `hitung` | Bagian pertama menurut urutan hitung; kumpulan tidak berurutan dihitung menurut pemecah seri | ditetapkan: HITUNG-52. Lihat A28 |
| A12 | `semua_benar` dan `ada_yang` atas anggota yang `tidak` dan anggota yang tidak dapat dihitung. Program menghitung semua anggota, sehingga hasilnya tidak dapat dihitung | `operasi.semua_benar` | Tulis di 06: ringkasan selalu menghitung semua anggota, berbeda dengan `dan` dan `atau` | ditetapkan: 06 §2.5 |
| A13 | `kurs` di `ubah` hanya dihitung bila mata uangnya berbeda. Uji kertas K2 bergantung pada ini, tetapi 06 belum menulisnya | `operasi.ubah` | Tulis di 06, seperti cabang `jika` yang tidak terpilih | ditetapkan: HITUNG-51, lalu `ubah_uang` di pustaka (0045) |
| A14 | Identitas di contoh dibuat baru dan acak (BUKTI-7), padahal pemecah seri memakai identitas sebagai urutan terakhir. Hasil contoh bisa berbeda dari satu jalan ke jalan berikutnya | `contoh` | Di dalam contoh, identitas diurutkan menurut nama setempat | ditetapkan: BUKTI-31 |
| A15 | Kapan `misalkan` dihitung: lebih dulu dan berurutan, atau hanya saat dipakai. Bedanya terlihat bila nilai `misalkan` tidak dapat dihitung tetapi tidak dipakai, misalnya kurs yang hanya perlu untuk mata uang lain, atau bila dua bagian gagal dengan alasan berbeda (A11) | `hitung.Penilai._misalkan` | Hanya saat dipakai, seperti cabang `jika` dan `kurs` di `ubah` (A13) | ditetapkan: HITUNG-51 |
| A16 | Satu aksi bisa ditolak beberapa kali oleh syarat yang sama. Di `bentrok_satu_hari`, sewa baru `r2` gagal, tetapi `r1` juga gagal, karena kini ada sewa lain yang beririsan. 08 §2.4 belum menyebut kapan contoh tolak lulus bila penolakannya lebih dari satu. Program: lulus bila semua penolakan oleh syarat yang disebut, dan hal serta waktu yang disebut ada di antara penolakan itu | `contoh._bandingkan_aksi` | Tulis aturan program ini di 08 §2.4 | ditetapkan: BUKTI-32, dengan `bentrok_satu_hari` sebagai contohnya di 08 §4 |
| A17 | Penggantian atau pengakhiran yang sasarannya kemudian dikoreksi. Contoh: tarif 100 sejak 1 Okt, diganti 150 sejak 1 Nov, lalu tarif 1 Okt dikoreksi menjadi 120. Menurut 01 §2.5 apa adanya, koreksi itu tidak pernah diganti, sehingga pada November ada dua tarif | `hitung.Gudang.berlaku` | Koreksi mengambil tempat sasarannya: penggantian dan pengakhiran atas sasaran itu berlaku juga untuk koreksinya | ditetapkan: 01 §2.5 langkah 3 |
| A18 | 06 §2.12 langkah 2 membaca syarat lagi pada waktu berlaku sesudah aksi, "tempat fakta tentang hal yang terpengaruh berubah", tetapi hal yang terpengaruh belum didefinisikan dengan cara yang bisa dihitung. Program memakai himpunan yang lebih luas: hal yang disentuh aksi dan semua hal dari konsep syarat itu | `syarat.Pemeriksa._syarat` | Syarat yang tidak membaca aksi dibaca untuk setiap hal dari konsepnya, pada waktu berlaku aksi dan setiap waktu berlaku fakta yang lebih kemudian. Diuji di langkah 6 | ditetapkan: 06 §2.12 langkah 2, HITUNG-38 (0047) |
| A19 | Sifat hitungan ditanyakan untuk hal yang pada *T* belum tergolong ke konsepnya, misalnya total sewa pada *T* sebelum fakta jenis sewanya berlaku | `hitung.Penilai.hitung` | Hasilnya kosong, seperti sifat tanpa fakta | ditetapkan: HITUNG-54 |
| A20 | Hasil sifat hitungan berbesaran yang berupa nol tanpa satuan, misalnya `jumlah` atas kumpulan kosong untuk total dalam uang. Satuannya tidak bisa ditentukan | `hitung.Penilai._periksa_satu` | Tidak dapat dihitung karena satuan tidak cocok; penulis aturan menulis `0 IDR` bila hasil kosong mungkin terjadi, dan mesin melaporkannya sebelum dibekukan | ditetapkan: HITUNG-55. Laporan sebelum dibekukan belum dijalankan |
| A21 | `pangkat` yang bukan bilangan bulat untuk angka negatif, misalnya (−2)^0,5, dan untuk angka bersatuan, misalnya akar 4 m² | `operasi.pangkat` | Angka negatif: tidak dapat dihitung, dengan macam alasan baru atau kesalahan tulisan. Bersatuan: boleh bila pangkat setiap satuan menjadi bilangan bulat | tidak berlaku lagi: pangkat pecahan keluar dari inti (0045) |
| A22 | Satuan berpangkat lebih dari 3 atau kurang dari −3, misalnya hasil cm × cm × cm × cm, tidak punya cara tulis di lampiran A | `nilai.Satuan.__str__` | Tulis ⁴, ⁵, dan seterusnya di lampiran A §2.3 | belum diatur; ditunda (0046) |
| A23 | `satuan(n)` untuk angka bersatuan majemuk, misalnya `IDR/malam`: daftar kode satuan hanya memuat kode tunggal | `operasi.satuan_sebagai_pilihan` | `satuan` hanya untuk satuan satu kode; yang lain tidak dapat dihitung, satuan tidak cocok | belum diatur; ditunda (0046) |
| A24 | `satuan(n)` untuk bilangan murni | `operasi.satuan` | Hasilnya kosong | belum diatur; ditunda (0046) |
| A25 | Pemecah seri untuk hal yang pada *T* tidak punya fakta jenis, misalnya rujukan ke hal yang sudah diakhiri, di dalam `lipat` dengan `urut` | `hitung.Penilai.seri` | Tidak dapat dihitung, urutan tidak tentu (A10) | belum diatur; ditunda (0046) |
| A26 | `riwayat(x.s, dalam: r)` bila `x` kosong | `hitung.Penilai._op_riwayat` | Kumpulan kosong, seperti `x.s` dari rujukan kosong yang menghasilkan kosong | belum diatur; ditunda (0046) |
| A27 | `riwayat` untuk sifat yang banyak nilainya: urutan nilai yang berlaku pada waktu yang sama | `hitung.Penilai._op_riwayat` | Menurut waktu berlaku, lalu waktu dicatat, seperti pembacaan fakta di 01 §2.5 | belum diatur; ditunda (0046) |
| A28 | HITUNG-52 melaporkan alasan bagian pertama, tetapi hasil `sumbangan` tidak berurutan dan bukan hal, sehingga tidak punya pemecah seri. Bila dua sumbangan tidak dapat dihitung dengan alasan berbeda, alasan mana yang dilaporkan belum ditentukan. Program menghitung sumbangan menurut urutan modul yang dipasang | `hitung.Penilai._sumbangan` | Sumbangan dihitung menurut alamat modulnya, lalu alamat sumbangannya | belum diputuskan; ditunda (0046) |
| A29 | Sifat yang nilainya kode satuan, misalnya mata uang asal sebuah kurs, belum bisa ditulis. `satuan(n)` menghasilkan pilihan dari daftar kode satuan, tetapi daftar itu belum beralamat, sehingga kartu sifat dan contoh tidak bisa menyebutnya (K2) | `contoh._nilai`, `operasi.satuan_sebagai_pilihan` | Daftar kode satuan beralamat `uniti/satuan/Satuan` ([`isi/daftar-kode.md`](../../isi/daftar-kode.md)). K2 kembali seperti uji kertas: mata uang asal dan tujuan kurs adalah pilihan | ditetapkan (0050) |
| A30 | Syarat yang memeriksa hari-hari ke depan dengan `deret` dan `pada` ditolak pada waktu berlaku aksi, bukan pada hari yang gagal. Contoh penolakan di 06 §2.12 menyebut "tenda T4, 21 Oktober", dan uji kertas P4 juga mengharapkan 21 Oktober. Padahal hal yang gagal adalah sewanya, dan 21 Oktober hanya ada di dalam ungkapan syarat. Sewa lain yang memakai hari itu juga ikut gagal | `syarat.Pemeriksa._syarat_pada` | Contoh di 06 §2.12 diperbaiki: sewa dan waktu berlaku aksi. Hari yang gagal bisa dicari pembaca penolakan dengan menghitung syaratnya per hari | ditetapkan: contoh penolakan di 06 §2.12 diperbaiki (0047) |
| A31 | Nilai syarat sebelum aksi (06 §2.12 langkah 3), untuk syarat yang memakai `sebelum` atau `aksi_ini`. Tanpa aksi, keduanya tidak punya arti. Dulu program berhenti dengan kesalahan tulisan (O3) | `syarat.Pemeriksa._syarat_pada` | Syarat yang membaca aksi dibaca sebagai belum ada sebelum aksi, sehingga aksi ditolak bila sesudahnya tidak. Pembelian besar yang sudah ada lalu diubah tanpa penyetuju tetap ditolak. Langkah 6: syarat seperti ini dibaca hanya untuk hal yang disentuh aksi, pada waktu berlaku aksi | ditetapkan: 06 §2.12 langkah 1 dan 3, HITUNG-57 (0047) |
| A32 | Rujukan yang boleh kosong dibandingkan dengan `=`, misalnya `u.induk_unit = ini` untuk unit teratas. Menurut 06 §2.9 hasilnya tidak dapat dihitung, sehingga seluruh `semua` gagal (O1) | — | Tetap: kosong yang diam-diam dianggap tidak sama bisa menyembunyikan data yang belum dicatat, misalnya penerimaan tanpa kas. Penulis memakai `ada(…) dan …`. Mesin SEBAIKNYA melaporkan perbandingan sifat yang tidak wajib tanpa `ada` sebelum aturan dibekukan, seperti HITUNG-55 | ditetapkan: 06 §2.9. Laporan sebelum dibekukan belum dijalankan |
