# Bukti

Status: draf

## 1. Tujuan

Setiap isi yang memuat logika harus membuktikan dirinya
([`00-prinsip.md`](../00-prinsip.md), P9). Bentuk bukti menetapkan cara sebuah
modul menunjukkan, dengan contoh yang bisa dijalankan mesin dan dibaca
manusia, bahwa aturan hitung dan syaratnya bekerja seperti yang dimaksud.
Contoh yang sama menjadi **kontrak**: pemakai tahu persis apa yang berubah
ketika sebuah modul, atau modul yang dipakainya, berganti versi.

## 2. Definisi

### 2.1 Contoh

**Contoh** adalah sekumpulan fakta, ditambah satu pertanyaan atau satu aksi,
dan hasil yang harus keluar darinya. Bentuknya selalu "bila fakta-fakta ini
ada, maka …".

Ada tiga macam contoh, dan hanya tiga:

| Macam | Bentuk | Contoh |
|---|---|---|
| **Contoh hitung** | fakta + pertanyaan pada (*T*, *D*) → hasil yang diharapkan | Sewa tiga malam × 50.000 → total 150.000 |
| **Contoh terima** | fakta + aksi → aksi diterima | Stok 5, disewa 2 → diterima |
| **Contoh tolak** | fakta + aksi → aksi ditolak oleh syarat atau aturan tertentu | Stok 1, disewa 2 → ditolak oleh `barang_cukup` |

Contoh adalah isi, ditulis di modul, dan punya alamat
([`02-alamat.md`](02-alamat.md)).

### 2.2 Bagian-bagian contoh

| Bagian | Artinya | Wajib? |
|---|---|---|
| **Alamat** | Nama permanennya | wajib |
| **Macam** | Hitung, terima, atau tolak | wajib |
| **Nama** | Judul singkat dalam bahasa manusia | wajib |
| **Penjelasan** | Apa yang ditunjukkan contoh ini dan kenapa hasilnya begitu, dalam bahasa yang bisa dibaca pemilik usaha | wajib |
| **Fakta** | Fakta-fakta awal, masing-masing dengan waktu berlaku dan waktu dicatat | wajib |
| **Pertanyaan** | Untuk contoh hitung: sifat hitungan, hal, parameter bila ada, *T*, dan *D* | wajib untuk contoh hitung |
| **Aksi** | Untuk contoh terima dan tolak: aksi yang dicoba, dengan fakta-faktanya | wajib untuk contoh terima dan tolak |
| **Hasil yang diharapkan** | Lihat §2.4 | wajib |
| **Domain** | Domain asal contoh, misalnya penyewaan atau klinik | wajib untuk kamus |
| **Zona waktu baku** | Zona yang dipakai untuk membaca tanggal sebagai saat di dalam contoh ([`03-nilai.md`](03-nilai.md), NILAI-10). Bila tidak ditulis, UTC | boleh |
| **Status** | Berlaku atau diganti (§2.7) | wajib |

Contoh dijalankan dengan **susunan modul versinya sendiri**: modul tempat
contoh itu ditulis, ditambah versi persis setiap modul yang dipakainya
([`07-perubahan.md`](07-perubahan.md) §2.5).

### 2.3 Hal dan aksi di dalam contoh

**Nama setempat.** Hal di dalam contoh tidak memakai identitas sungguhan.
Hal itu diberi **nama setempat**, misalnya `tenda`, `r1`, atau `sari`, yang
hanya berlaku di dalam contoh itu. Saat contoh dijalankan, mesin memberi
setiap nama setempat identitas baru yang tidak pernah dipakai di luar contoh.
Urutan identitas itu mengikuti urutan nama setempatnya, yang dibandingkan
huruf demi huruf menurut nomor Unicode-nya, sehingga `r10` sebelum `r2`.
Urutan ini perlu karena pemecah seri memakai identitas sebagai urutan
terakhir ([`06-aturan-hitung.md`](06-aturan-hitung.md) §2.6). Dengan begitu
hasil contoh sama setiap kali dijalankan.

**Terpisah dari fakta nyata.** Contoh dijalankan di ruang tersendiri. Fakta
contoh tidak pernah tercampur dengan fakta nyata sebuah organisasi, dan fakta
nyata tidak pernah ikut terbaca oleh contoh.

**Waktu dicatat ditulis.** Di luar contoh, waktu dicatat selalu diberikan
pencatat ([`01-fakta.md`](01-fakta.md), FAKTA-15). Di dalam contoh, waktu
dicatat ditulis, karena contoh menggambarkan apa yang sudah terjadi. Dengan
begitu contoh bisa menguji pembacaan pada dua waktu, misalnya pengeluaran yang
terlambat dicatat.

**Fakta awal tidak diperiksa.** Fakta-fakta awal dianggap sudah tercatat.
Fakta itu tidak diperiksa oleh syarat maupun oleh sifat wajib, sehingga contoh
cukup memuat fakta yang dibutuhkan. Yang diperiksa hanya aksi di contoh terima
dan contoh tolak.

**Aksi boleh diringkas.** Bagian aksi yang tidak penting untuk sebuah contoh
boleh tidak ditulis. Bagian itu diisi dengan **aksi contoh baku**: pelaku
"pelaku contoh", sumber "contoh". Bagian yang diperiksa aturan, misalnya
penyetuju dalam syarat persetujuan, wajib ditulis.

### 2.4 Hasil yang diharapkan

| Macam | Hasil yang diharapkan |
|---|---|
| Contoh hitung | Satu nilai; kosong; atau tidak dapat dihitung dengan macam alasannya ([`06-aturan-hitung.md`](06-aturan-hitung.md) §2.9) |
| Contoh terima | Aksi diterima. Boleh ditambah pertanyaan hitung sesudah aksi, dengan hasilnya |
| Contoh tolak | Aksi ditolak, dengan syarat atau aturan bentuk yang menolaknya. Boleh ditambah hal dan waktu berlaku tempat syarat gagal |

Hasil dibandingkan **persis**:

- angka sama persis, termasuk satuannya, tanpa "kira-kira";
- untuk sifat yang banyak nilainya, anggota kumpulannya sama, tanpa melihat
  urutan;
- rujukan dibandingkan menurut nama setempat;
- untuk tidak dapat dihitung, yang dibandingkan adalah macam alasannya, bukan
  kalimat keterangannya.

Contoh tolak lulus hanya bila aksinya ditolak **oleh syarat yang disebut**.
Aksi yang ditolak oleh hal lain, misalnya sifat wajib yang terlupa di
contohnya, membuat contoh itu gagal.

Satu aksi bisa ditolak beberapa kali oleh syarat yang sama, untuk hal atau
waktu berlaku yang berbeda. Contoh tolak lulus bila **setiap** penolakan
berasal dari syarat atau aturan bentuk yang disebut, dan, bila hal atau
waktu berlaku disebut, minimal satu penolakan ada di hal dan waktu itu.
Penolakan lain tidak perlu ditulis.

### 2.5 Kapan contoh wajib ada

| Isi | Contoh yang wajib |
|---|---|
| Setiap sifat hitungan | Minimal satu contoh hitung |
| Setiap sumbangan | Minimal satu contoh hitung atas hitungan yang disumbangnya, yang memperlihatkan sumbangan itu |
| Setiap syarat | Minimal satu contoh terima dan satu contoh tolak oleh syarat itu |
| Di kamus | Hal di atas, dari minimal dua domain yang berbeda |

Contoh terima dan contoh tolak bersama-sama membuktikan bahwa sebuah syarat
tidak selalu menolak dan tidak pernah lupa menolak.

Sebaiknya ada juga contoh untuk hasil yang tidak dapat dihitung, bila
aturannya bisa gagal, misalnya karena memakai `satu`, `÷`, atau kurs.

**Contoh tidak membuktikan bahwa aturannya benar** menurut akuntansi, hukum,
atau kebiasaan sebuah domain. Contoh membuktikan bahwa aturan menghasilkan
apa yang dinyatakan pembuatnya. Karena itu hasil yang diharapkan sebaiknya
dihitung **tanpa menjalankan aturan itu**, misalnya dengan tangan atau oleh
orang lain. Hasil yang disalin dari keluaran aturan itu sendiri tidak
membuktikan apa-apa.

### 2.6 Gerbang pembekuan

Sebuah versi **tidak bisa dibekukan** ([`07-perubahan.md`](07-perubahan.md)
§2.1) kecuali:

1. setiap isi yang wajib punya contoh sudah punya contoh menurut §2.5;
2. setiap contohnya yang berlaku **terbukti**: dijalankan dengan susunan modul
   versi itu, dan hasilnya sama persis dengan yang diharapkan;
3. setiap contoh dari versi sebelumnya sudah dijalankan ulang menurut §2.7.

Contoh dijalankan oleh implementasi yang mengikuti standar pada tingkat yang
cukup untuk aturan-aturannya (§2.9). Catatan pembekuan sebaiknya menyebut
implementasi yang menjalankannya.

### 2.7 Kontrak antarversi

Saat versi baru sebuah modul disiapkan, setiap contoh yang berlaku dari versi
sebelumnya **dijalankan lagi** dengan versi baru.

- Bila semuanya lulus, perilaku modul tidak berubah untuk apa pun yang pernah
  dicontohkan.
- Bila ada yang gagal, pemilik memilih satu dari dua:
  - memperbaiki aturannya sampai contoh itu lulus lagi; atau
  - menandai contoh lama itu **diganti**, dengan alasan, dan sebaiknya dengan
    contoh penggantinya.

Contoh **tidak pernah dihapus**. Contoh yang diganti tetap terbaca, tidak
dijalankan lagi, dan tetap menunjukkan bagaimana modul itu dulu berperilaku.

Setiap contoh yang diganti karena gagal dilaporkan mesin sebagai **perilaku
berubah**, bersama jenis perubahan antarversi (tambah, ubah, usang;
[`07-perubahan.md`](07-perubahan.md) §2.2). Laporan itu menyebut contohnya,
hasil lama, hasil baru, dan alasan pemiliknya. Siapa pun yang akan memasang
versi baru bisa membacanya **sebelum** memasang.

Contoh: kamus versi 4 mengubah pembulatan penyusutan dari "sisa ke bulan
terakhir" menjadi "sisa ke bulan pertama". Contoh lama "akumulasi per 31 Maret
999.999" gagal, karena hasil barunya 1.000.011. Pemilik kamus menandainya
diganti dengan alasan "mengikuti kebijakan baru", dan menambah contoh baru.
Setiap pemakai kamus melihat satu baris perilaku berubah, lengkap dengan kedua
angkanya.

### 2.8 Kontrak antarmodul

Modul Rudi memakai kamus versi 3. Contoh-contoh milik Rudi sudah terbukti
dengan kamus versi 3.

Sebelum Rudi pindah ke kamus versi 4, semua contoh Rudi **dijalankan ulang**
dengan kamus versi 4. Yang gagal diperlakukan seperti di §2.7: Rudi
memperbaiki modulnya, atau menandai contohnya diganti. Dengan begitu Rudi tahu
persis apakah perpindahan itu aman, **sebelum** membekukan versi yang
memakainya.

Hasil di sebuah organisasi bisa berbeda dengan hasil contoh, karena
organisasi itu memasang modul lain yang ikut menyumbang. Contoh membuktikan
logika dalam susunan modul yang disebutnya. Organisasi yang ingin mengikat
susunannya sendiri boleh menulis contoh di modulnya sendiri, dengan memakai
modul-modul yang dipasangnya.

### 2.9 Uji kesesuaian

Standar sendiri juga membuktikan dirinya dengan cara yang sama. **Uji
kesesuaian** adalah kumpulan contoh milik standar, dengan bentuk yang sama
seperti contoh di modul, untuk menguji **implementasi**:

| Kelompok | Yang diuji |
|---|---|
| Fakta | Pembacaan pada dua waktu, keenam ragam, penolakan fakta yang salah bentuk |
| Nilai dan konsep | Jenis nilai, satuan, zona waktu baku, pemeriksaan per aksi, turunan |
| Hitung tingkat 1 | Setiap operasi dasar, kosong dan tidak dapat dihitung, angka pasti, satuan |
| Hitung tingkat 2 | Urut dan lipat, termasuk pemecah seri |
| Hitung tingkat 3 | Rekursi dan putaran |
| Syarat | Pemeriksaan per aksi, penolakan, catatan penolakan |
| Perubahan dan bukti | Versi, contoh yang diganti, laporan perilaku berubah |

Uji kesesuaian beralamat di bawah pemilik `standar` dan disimpan di
[`uji/`](../uji/README.md).

- Sebuah implementasi menyatakan **tingkat** yang didukungnya: 1, 2, atau 3.
- Implementasi boleh menyatakan **mengikuti Standar Uniti** hanya bila lulus
  semua contoh uji kesesuaian untuk tingkatnya dan tingkat di bawahnya,
  ditambah semua kelompok di luar hitungan.
- Pernyataan itu selalu menyebut versi standar dan tingkatnya, misalnya
  "mengikuti Standar Uniti v0.1, tingkat 2".
- Implementasi menolak memasang modul yang memuat aturan di atas tingkatnya,
  dengan menyebut aturan mana. Ia tidak boleh menjalankan sebagian lalu
  diam-diam memberi hasil yang berbeda.

Siapa yang boleh memakai nama Uniti untuk pernyataan seperti ini, dan apakah
ada sertifikasinya, belum diputuskan
([`kajian/01-ekosistem.md`](../kajian/01-ekosistem.md), B7). Uji kesesuaian
adalah dasar teknisnya, apa pun keputusan itu.

## 3. Aturan

**Bentuk contoh**

- **BUKTI-1.** Setiap contoh WAJIB salah satu dari tiga macam: hitung, terima,
  atau tolak.
- **BUKTI-2.** Setiap contoh WAJIB memiliki alamat, macam, nama, penjelasan,
  fakta, hasil yang diharapkan, dan status.
- **BUKTI-3.** Contoh hitung WAJIB menyebut sifat hitungan, hal, parameter
  bila ada, *T*, dan *D*.
- **BUKTI-4.** Contoh terima dan contoh tolak WAJIB menyebut aksi yang dicoba.
  Contoh tolak WAJIB menyebut syarat atau aturan bentuk yang menolaknya.
- **BUKTI-5.** Hasil yang diharapkan WAJIB dibandingkan persis menurut §2.4.
- **BUKTI-32.** Contoh tolak WAJIB lulus hanya bila setiap penolakan berasal
  dari syarat atau aturan bentuk yang disebut, dan, bila hal atau waktu
  berlaku disebut, minimal satu penolakan ada di hal dan waktu itu.
- **BUKTI-6.** Contoh WAJIB dijalankan dengan susunan modul versinya sendiri.

**Hal dan data di dalam contoh**

- **BUKTI-7.** Hal di dalam contoh WAJIB memakai nama setempat. Saat contoh
  dijalankan, setiap nama setempat WAJIB diberi identitas yang tidak pernah
  dipakai di luar contoh.
- **BUKTI-31.** Identitas yang diberikan kepada nama setempat WAJIB berurutan
  menurut nama setempatnya, dibandingkan huruf demi huruf menurut nomor
  Unicode-nya.
- **BUKTI-8.** Fakta contoh TIDAK BOLEH tercampur dengan fakta nyata, dan
  fakta nyata TIDAK BOLEH terbaca oleh contoh.
- **BUKTI-9.** Contoh TIDAK BOLEH memuat data pribadi yang nyata.
- **BUKTI-10.** Fakta di dalam contoh WAJIB menyebut waktu berlaku dan waktu
  dicatatnya. Bagian aksi yang tidak ditulis WAJIB dibaca sebagai aksi contoh
  baku.
- **BUKTI-11.** Penjelasan contoh SEBAIKNYA bisa dipahami orang yang bukan
  pemrogram.
- **BUKTI-12.** Hasil yang diharapkan SEBAIKNYA dihitung tanpa menjalankan
  aturan yang dicontohkan.
- **BUKTI-29.** Contoh yang tidak menyebut zona waktu baku WAJIB dijalankan
  dengan zona UTC.
- **BUKTI-30.** Fakta awal sebuah contoh TIDAK BOLEH diperiksa oleh syarat
  atau sifat wajib. Hanya aksi di contoh terima dan contoh tolak yang
  diperiksa.

**Kewajiban contoh**

- **BUKTI-13.** Setiap sifat hitungan WAJIB memiliki minimal satu contoh
  hitung.
- **BUKTI-14.** Setiap sumbangan WAJIB memiliki minimal satu contoh hitung
  yang memperlihatkan sumbangan itu.
- **BUKTI-15.** Setiap syarat WAJIB memiliki minimal satu contoh terima dan
  minimal satu contoh tolak oleh syarat itu.
- **BUKTI-16.** Di kamus, contoh untuk setiap sifat hitungan, sumbangan, dan
  syarat WAJIB datang dari minimal dua domain yang berbeda.
- **BUKTI-17.** Aturan yang bisa menghasilkan tidak dapat dihitung SEBAIKNYA
  memiliki contoh untuk hasil itu.

**Pembekuan dan antarversi**

- **BUKTI-18.** Sebuah versi TIDAK BOLEH dibekukan kecuali memenuhi §2.6.
- **BUKTI-19.** Contoh yang berlaku dari versi sebelumnya WAJIB dijalankan
  ulang dengan versi baru. Yang gagal WAJIB diperbaiki atau ditandai diganti
  sebelum versi baru dibekukan.
- **BUKTI-20.** Contoh yang ditandai diganti WAJIB menyebut alasan, dan
  SEBAIKNYA menyebut contoh penggantinya.
- **BUKTI-21.** Contoh TIDAK BOLEH dihapus. Contoh yang diganti WAJIB tetap
  terbaca, dan TIDAK BOLEH dijalankan lagi sebagai syarat pembekuan.
- **BUKTI-22.** Mesin WAJIB melaporkan setiap contoh yang diganti karena
  gagal sebagai perilaku berubah, dengan hasil lama, hasil baru, dan
  alasannya.
- **BUKTI-23.** Laporan perilaku berubah SEBAIKNYA ditunjukkan kepada
  organisasi sebelum ia memasang versi baru.

**Antarmodul**

- **BUKTI-24.** Sebelum sebuah modul membekukan versi yang memakai versi baru
  dari modul lain, semua contohnya WAJIB dijalankan dengan versi baru itu.

**Uji kesesuaian**

- **BUKTI-25.** Uji kesesuaian WAJIB ditulis dalam bentuk contoh menurut
  dokumen ini, di bawah pemilik `standar`.
- **BUKTI-26.** Implementasi WAJIB menyatakan tingkat yang didukungnya.
- **BUKTI-27.** Implementasi BOLEH menyatakan mengikuti Standar Uniti hanya
  bila lulus semua contoh uji kesesuaian menurut §2.9. Pernyataan itu WAJIB
  menyebut versi standar dan tingkatnya.
- **BUKTI-28.** Implementasi WAJIB menolak memasang modul yang memuat aturan
  di atas tingkatnya, dengan menyebut aturan mana.

## 4. Contoh

**Penyewaan: contoh hitung.**

```
contoh rudi/penyewaan/sewa_tiga_malam
  macam        hitung
  nama         Sewa tiga malam
  penjelasan   Tenda bertarif 50.000 sehari disewa dari 6 sampai 9 Oktober.
               Tiga malam, jadi totalnya 150.000.
  zona         WIB
  fakta        dicatat 6 Okt 2026 10.00
    tenda  jenis         Barang           berlaku 1 Okt 2026
    tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    r1     jenis         Sewa             berlaku 6 Okt 2026
    r1     barang        tenda            berlaku 6 Okt 2026
    r1     mulai         6 Okt 2026       berlaku 6 Okt 2026
    r1     selesai       9 Okt 2026       berlaku 6 Okt 2026
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 6 Okt 2026 12.00
  hasil        150.000 IDR
```

Fakta-fakta awal dicatat oleh aksi contoh baku. Cara menulis contoh dirinci di
[`lampiran/A-tata-tulis.md`](../lampiran/A-tata-tulis.md) §2.9.

**Penyewaan: contoh tolak dan contoh terima** untuk syarat `tidak_bentrok`.
Faktanya sama: tenda unik sudah disewa `r1` untuk 10 sampai 13 Oktober.

| Contoh | Aksi | Hasil |
|---|---|---|
| `bentrok_satu_hari` (tolak) | Catat sewa `r2`, tenda, 12 sampai 14 Oktober | Ditolak oleh `rudi/penyewaan/tidak_bentrok`, hal `r2` |
| `bersambung_tanpa_bentrok` (terima) | Catat sewa `r2`, tenda, 13 sampai 15 Oktober | Diterima, karena sewa pertama berakhir sebelum 13 Oktober |

Di `bentrok_satu_hari`, syarat itu gagal dua kali: untuk `r2`, dan juga untuk
`r1`, karena kini ada sewa lain yang beririsan dengannya. Contoh itu tetap
lulus, karena kedua penolakan oleh syarat yang disebut, dan salah satunya di
hal `r2` (BUKTI-32).

**Organisasi: contoh tolak dengan penyetuju.** Syarat `disetujui_bila_besar`
([`06-aturan-hitung.md`](06-aturan-hitung.md) §2.12). Fakta: `sari` punya
kontrak dengan jabatan manajer. Aksi: catat pembelian 12.000.000 IDR, pelaku
`sari`, penyetuju `sari`. Hasil: ditolak oleh `disetujui_bila_besar`, karena
penyetuju sama dengan pelaku. Di sini aksinya tidak boleh diringkas, karena
pelaku dan penyetujunya justru yang diuji.

**Klinik: contoh hitung untuk tidak dapat dihitung.** Klaim 5.000.000 dengan
polis yang plafonnya belum dicatat. Tanya: `klaim1.dibayar`, sifat hitungan
yang membaca bagian klaim itu dari `Polis.pembayaran`
([`06-aturan-hitung.md`](06-aturan-hitung.md) §4). Hasil: tidak dapat
dihitung, macam alasan **nilai kosong**.

Contoh lebih banyak, dari 12 domain, ada di
[`uji/01-hitung.md`](../uji/01-hitung.md). Setiap kasus di sana kelak ditulis
ulang dalam bentuk ini.

## 5. Bukan contoh

- **Contoh dengan nama dan nomor telepon pelanggan sungguhan**, disalin dari
  database.
- **Hasil "kira-kira 150.000".** Hasil dibandingkan persis.
- **Contoh yang dihapus** karena tidak lulus lagi di versi baru. Contoh itu
  ditandai diganti.
- **Hasil yang diharapkan diisi dengan menjalankan aturannya lalu menyalin
  keluarannya.**
- **Contoh yang memakai "versi terbaru" kamus.** Contoh selalu dijalankan
  dengan versi persis.
- **"Contoh" berupa uraian tanpa fakta**, misalnya "total bayar adalah tarif
  dikali lama sewa". Itu arti, bukan bukti.

## 6. Alasan

- **Tiga macam contoh**, karena isi hanya punya dua macam logika: yang
  menghitung dan yang menolak. Syarat butuh dua macam contoh supaya terbukti
  ke dua arah. ([`keputusan/0036`](../keputusan/0036-tiga-macam-contoh.md))
- **Contoh wajib, dan menjadi gerbang pembekuan**, supaya P9 dijaga mesin,
  bukan hanya dianjurkan.
  ([`keputusan/0037`](../keputusan/0037-contoh-wajib.md))
- **Contoh sebagai kontrak antarversi dan antarmodul.** Jenis perubahan dari
  tahap 2 hanya menunjukkan **apa** yang berubah; contoh menunjukkan **akibatnya**
  pada angka. ([`keputusan/0038`](../keputusan/0038-contoh-sebagai-kontrak.md))
- **Nama setempat, tanpa data pribadi nyata**, supaya contoh boleh dibagikan
  ke siapa pun, dan tidak pernah tercampur dengan catatan nyata.
  ([`keputusan/0039`](../keputusan/0039-data-dalam-contoh.md))
- **Uji kesesuaian dengan bentuk yang sama**, supaya standar diuji dengan cara
  yang sama seperti isi, dan siapa pun bisa membuat implementasi lalu
  membuktikannya. ([`keputusan/0040`](../keputusan/0040-uji-kesesuaian.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Contoh sebagai "bila … maka …" | *Given–When–Then* di Gherkin; *golden test* |
| Contoh yang dibaca manusia dan dijalankan mesin | *doctest* di Python; *Specification by Example* |
| Kontrak antarmodul | *consumer-driven contract testing* |
| Perilaku berubah antarversi | *Semantic Versioning*, tetapi di sini akibatnya dihitung dari contoh |
| Uji kesesuaian | rangkaian uji W3C untuk RDF dan SHACL; DMN TCK; rangkaian uji kesesuaian XBRL |
| Tanpa data pribadi nyata | data sintetis; ISO/IEC 20889 tentang de-identifikasi |

## 8. Pertanyaan terbuka

1. **Siapa yang menjalankan contoh saat pembekuan.** Bila pembekuan terjadi di
   mesin milik pembuat modul, bagaimana pihak lain bisa percaya bahwa
   contohnya memang terbukti? Bergantung pada daftar modul ekosistem
   ([`kajian/01-ekosistem.md`](../kajian/01-ekosistem.md), C4).
2. **Contoh besar.** Uji skala membutuhkan jutaan fakta buatan. Apakah contoh
   boleh berupa pembuat data, bukan daftar fakta?
3. **Contoh untuk jembatan.** Apakah jembatan "sama persis" antar dua modul
   perlu dibuktikan dengan contoh?
4. **Format penyimpanan contoh.** Bentuk tulisan di §4 adalah notasi acuan,
   dirinci di [`lampiran/A-tata-tulis.md`](../lampiran/A-tata-tulis.md) §2.9.
   Zona waktu baku sebuah contoh dan fakta awal yang tidak diperiksa
   ditambahkan saat tata tulis ditulis
   ([`keputusan/0043`](../keputusan/0043-pelengkap-dari-tata-tulis.md)).
   Urutan identitas di contoh dan contoh tolak dengan beberapa penolakan
   ditambahkan dari penghitung acuan
   ([`keputusan/0044`](../keputusan/0044-pelengkap-dari-penghitung-acuan.md)).
5. **Siapa yang menandai perilaku berubah di kamus.** Untuk kamus, apakah
   penandaan contoh diganti perlu persetujuan lebih dari satu pihak? Dibahas
   bersama tata kelola ([`kajian/01-ekosistem.md`](../kajian/01-ekosistem.md),
   A2).
