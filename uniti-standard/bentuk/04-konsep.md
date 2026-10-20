# Konsep dan sifat

Status: draf

## 1. Tujuan

Konsep dan sifat adalah kata-kata yang dipakai untuk mencatat fakta. Bentuk
konsep memastikan setiap kata punya arti yang jelas bagi manusia maupun mesin,
bisa dipakai bersama oleh pembuat yang berbeda tanpa bertabrakan, dan bisa
diperluas oleh siapa pun tanpa meminta izin dan tanpa menyalin.

## 2. Definisi

### 2.1 Konsep dan kartu konsep

**Konsep** adalah satu golongan hal, misalnya Transaksi, Sewa, Pasien, atau
Kelas. Setiap konsep dijelaskan dengan **kartu konsep**:

| Bagian kartu | Artinya | Wajib? |
|---|---|---|
| **Alamat** | Nama permanennya ([`02-alamat.md`](02-alamat.md)) | wajib |
| **Label** | Namanya dalam bahasa manusia (§2.6) | wajib, minimal satu bahasa |
| **Arti** | Apa konsep ini, dalam satu atau dua kalimat | wajib |
| **Yang termasuk** | Contoh hal yang tergolong ke konsep ini | wajib, minimal satu |
| **Yang tidak termasuk** | Contoh hal yang mirip tetapi tidak tergolong, beserta alasannya | wajib, minimal satu |
| **Induk** | Konsep yang lebih umum (§2.4) | boleh, paling banyak satu |
| **Sifat-sifatnya** | Sifat yang berlaku untuk konsep ini (§2.3) | boleh |
| **Jembatan** | Padanannya di standar luar atau modul lain ([`05-hubungan.md`](05-hubungan.md)) | boleh |
| **Catatan** | Keterangan tambahan | boleh |

Konsep di **kamus** memakai syarat yang lebih ketat: "yang termasuk" dan "yang
tidak termasuk" masing-masing diambil dari minimal dua domain yang berbeda.

### 2.2 Sifat berdiri sendiri

**Sifat** punya alamat sendiri dan tidak menjadi milik satu konsep. Sifat
`uniti/umum/nama` artinya sama di mana pun ia dipakai, baik untuk orang,
barang, maupun kelas. Setiap sifat dijelaskan dengan **kartu sifat**:

| Bagian kartu | Artinya | Wajib? |
|---|---|---|
| **Alamat** | Nama permanennya | wajib |
| **Label** | Namanya dalam bahasa manusia | wajib, minimal satu bahasa |
| **Arti** | Apa yang dinyatakan sifat ini | wajib |
| **Jenis nilai** | Salah satu dari tujuh jenis nilai ([`03-nilai.md`](03-nilai.md) §2.1) | wajib |
| **Besaran** | Untuk angka: macam ukurannya ([`03-nilai.md`](03-nilai.md) §2.3) | boleh, hanya untuk angka |
| **Arah** | Untuk angka: apa arti angka positif ([`03-nilai.md`](03-nilai.md) §2.3) | wajib untuk angka |
| **Konsep yang dirujuk** | Untuk rujukan: golongan hal yang boleh dirujuk | wajib untuk rujukan |
| **Daftar pilihan** | Untuk pilihan: daftar yang dipakai | wajib untuk pilihan |
| **Banyaknya nilai** | **Satu** atau **banyak** nilai yang berlaku pada satu waktu | wajib |
| **Waktu berlaku** | Apakah fakta dengan sifat ini memakai tanggal atau saat ([`03-nilai.md`](03-nilai.md) §2.4) | boleh |
| **Data pribadi** **[sementara]** | Apakah nilainya menyangkut pribadi seseorang (§2.8) | wajib |
| **Jembatan**, **catatan** | Seperti di kartu konsep | boleh |

Contoh banyaknya nilai: tanggal lahir hanya **satu**, nomor telepon bisa
**banyak**. Untuk sifat yang satu, nilai baru wajib mengganti atau mengoreksi
nilai lama ([`01-fakta.md`](01-fakta.md), FAKTA-14).

### 2.3 Sifat yang berlaku untuk sebuah konsep

Sebuah sifat **berlaku untuk** sebuah konsep bila ada pernyataan yang
menghubungkan keduanya. Pernyataan itu menyebut juga apakah sifatnya **wajib**
untuk konsep tersebut. Sifat yang sama boleh wajib untuk satu konsep dan tidak
wajib untuk konsep lain.

Pernyataan "berlaku untuk" boleh ditulis oleh siapa pun, di modulnya sendiri:

| Siapa menulis | Contoh | Boleh wajib? |
|---|---|---|
| **Pemilik konsep**, memakai sifat miliknya sendiri | `rudi/penyewaan/tanggal_sewa` berlaku untuk `rudi/penyewaan/Sewa` | ya |
| **Pemilik konsep**, memakai sifat milik orang lain | `uniti/umum/catatan` berlaku untuk `klinik-sehat/rekam/RekamMedis` | ya |
| **Pihak lain**, menambah sifat ke konsep yang bukan miliknya | `rudi/penyewaan/nomor_plat` berlaku untuk `uniti/barang/Barang` | **tidak** |

Cara ketiga adalah kunci modularitas: Rudi menambah apa yang ia butuhkan tanpa
mengubah kamus dan tanpa membuat konsep baru. Tambahannya tidak boleh wajib,
karena modul lain yang mencatat Barang tidak tahu apa-apa tentang
`nomor_plat`. Bila Rudi butuh sifat yang wajib, ia membuat konsep turunan
miliknya sendiri, misalnya `rudi/penyewaan/Mobil` dengan induk Barang.

Sebuah pernyataan "berlaku untuk" hanya berlaku bagi organisasi yang memasang
modul tempat pernyataan itu ditulis.

### 2.4 Konsep turunan

Sebuah konsep boleh menyatakan **satu induk**: "Sewa adalah jenis dari
Transaksi". Akibatnya:

- setiap sifat yang berlaku untuk induk, termasuk yang wajib, juga berlaku
  untuk turunannya;
- hal yang tergolong ke turunan juga tergolong ke induknya. Sewa R1 adalah
  sebuah Transaksi.

Konsep turunan boleh menambah sifat, dan boleh menjadikan sifat yang tidak
wajib di induk menjadi wajib untuk dirinya. Sifat yang wajib di induk tetap
wajib di turunannya.

Konsep tanpa induk berdiri di puncak. Bentuk tidak menyediakan satu konsep
puncak untuk semua hal.

### 2.5 Jenis dan peran

**Jenis** adalah apa sebuah hal itu sebenarnya: Orang, Organisasi, Barang,
Sewa. Jenis tidak berubah selama hal itu ada.

**Peran** adalah kedudukan sebuah hal dalam hubungannya dengan hal lain:
pelanggan, karyawan, penyewa, wali murid. Peran **bukan jenis**. Peran dicatat
sebagai **rujukan dari hal lain**:

| Bukan begini | Melainkan begini |
|---|---|
| Budi berjenis Pelanggan | sewa R1 → pelanggan → Budi |
| Budi berjenis Karyawan | kontrak K5 → karyawan → Budi |

Dengan begitu satu orang tetap satu hal, berapa pun perannya, dan setiap
perannya punya waktu mulai dan selesai sendiri. Pertanyaan "siapa saja
pelanggan Rudi" dijawab dengan membaca rujukan, bukan dengan memeriksa jenis.

Sebuah hal **boleh** punya lebih dari satu jenis, bila keduanya memang apa hal
itu sebenarnya dan tidak saling turunan. Hal ini jarang.

Fakta jenis hanya boleh **dikoreksi** atau **ditarik** bila pencatatannya
salah. Fakta jenis tidak diganti dan tidak diakhiri, karena hal tidak berganti
jenis. Sesuatu yang memang berubah, misalnya usulan yang menjadi kontrak,
dicatat sebagai sifat (status), atau sebagai dua hal yang saling merujuk.

### 2.6 Label

Label adalah nama konsep, sifat, daftar pilihan, atau pilihan dalam bahasa
manusia. Setiap label membawa kode bahasa ([`03-nilai.md`](03-nilai.md) §2.5).

- Untuk setiap bahasa, ada **satu label utama**.
- Boleh ada **label lain**: sebutan sehari-hari, singkatan, atau istilah
  setempat. Contoh: label utama "Pihak", label lain "Mitra" dan "Relasi".
- Label boleh berubah kapan saja tanpa mengubah alamat atau arti
  ([`02-alamat.md`](02-alamat.md), ALAMAT-10).

### 2.7 Pemeriksaan per aksi

Fakta dicatat satu per satu, tetapi sebuah aksi mencatat beberapa fakta
sekaligus ([`01-fakta.md`](01-fakta.md), FAKTA-18). Karena itu syarat yang
menyangkut beberapa fakta diperiksa **per aksi**, setelah semua fakta dalam
aksi itu diperhitungkan:

- setiap hal yang disentuh aksi itu wajib punya nilai untuk setiap sifat yang
  wajib bagi jenisnya;
- setiap sifat yang dipakai wajib berlaku untuk jenis subjeknya;
- setiap rujukan wajib menunjuk hal yang tergolong ke konsep yang dirujuk.

**Waktu yang disentuh** sebuah aksi adalah waktu berlaku setiap faktanya,
ditambah waktu berlaku sasaran setiap koreksi, penarikan, dan penghitaman.
Ketiganya mengubah keadaan pada waktu sasarannya, misalnya koreksi yang
menggeser tanggal. Penggantian dan pengakhiran hanya mengubah keadaan sejak
waktu berlakunya sendiri, jadi waktu sasarannya tidak ikut. Sifat wajib
diperiksa pada setiap waktu yang disentuh.

Pemeriksaan kedua dan ketiga di atas hanya untuk fakta yang menyatakan nilai
(pernyataan, penggantian, dan koreksi), dibaca pada waktu berlaku fakta itu.
Penarikan, pengakhiran, dan penghitaman tidak menyatakan nilai baru, jadi
menarik seluruh catatan yang salah dalam satu aksi tetap bisa dilakukan.

Bila salah satu syarat tidak terpenuhi, **seluruh aksi ditolak**, dan tidak ada
satu fakta pun dari aksi itu yang tercatat.

Contoh: aksi "daftarkan pasien" mencatat jenis Pasien, nama, dan tanggal lahir
sekaligus. Aksi yang hanya mencatat jenis Pasien, tanpa nama yang wajib,
ditolak.

### 2.8 Data pribadi **[sementara]**

> Tanda ini menyertai penghitaman ([`01-fakta.md`](01-fakta.md) §2.6), yang
> masih menunggu tinjauan hukum perlindungan data. Bentuknya ditulis sekarang,
> tetapi masih bisa berubah.

Setiap kartu sifat menyatakan **ya** atau **tidak**: apakah nilainya
menyangkut pribadi seseorang. Contoh yang ya: nama, nomor telepon, alamat
rumah, tanggal lahir, diagnosis. Contoh yang tidak: harga, jumlah, tanggal
sewa. Hanya fakta dengan sifat bertanda ya yang boleh dihitamkan.

### 2.9 Perubahan yang mengubah arti

Kartu konsep dan kartu sifat boleh berubah dari versi ke versi
([`07-perubahan.md`](07-perubahan.md)), tetapi sebagian perubahan mengubah
arti dan karena itu wajib memakai alamat baru:

| Mengubah arti: wajib alamat baru | Tidak mengubah arti: boleh di alamat yang sama |
|---|---|
| Mengganti jenis nilai, besaran, konsep yang dirujuk, atau daftar pilihan sebuah sifat | Mengganti atau menambah label |
| Mengganti banyaknya nilai (satu ↔ banyak), atau arah sebuah angka | Memperjelas arti tanpa mengubahnya |
| Mengganti atau menambah induk sebuah konsep | Menambah yang termasuk, yang tidak termasuk, jembatan, catatan |
| Mengganti tanda data pribadi dari ya ke tidak | Menambah sifat yang berlaku untuk konsep |
| Menutup daftar pilihan atau hitungan yang terbuka | Menjadikan sifat wajib atau tidak wajib untuk sebuah konsep |
| | Membuka daftar pilihan atau hitungan yang tertutup; mengganti tanda data pribadi dari tidak ke ya |
| | Memperbaiki aturan sebuah sifat hitungan. Akibatnya pada angka dilaporkan sebagai perilaku berubah ([`08-bukti.md`](08-bukti.md) §2.7) |

Menjadikan sebuah sifat wajib tidak mengubah arti fakta yang sudah ada, tetapi
memperketat aksi berikutnya. Mesin yang menghitung jenis perubahan
([`07-perubahan.md`](07-perubahan.md) §2.2) WAJIB melaporkannya secara
tersendiri, supaya pemakai tahu sebelum memasang versi itu.

## 3. Aturan

**Kartu**

- **KONSEP-1.** Setiap konsep WAJIB memiliki kartu konsep dengan alamat,
  label, arti, minimal satu yang termasuk, dan minimal satu yang tidak
  termasuk.
- **KONSEP-2.** Konsep di kamus WAJIB memberi yang termasuk dan yang tidak
  termasuk dari minimal dua domain yang berbeda.
- **KONSEP-3.** Setiap sifat WAJIB memiliki kartu sifat dengan alamat, label,
  arti, jenis nilai, banyaknya nilai, dan tanda data pribadi.
- **KONSEP-4.** Sifat rujukan WAJIB menyebut tepat satu konsep yang dirujuk.
  Sifat pilihan WAJIB menyebut tepat satu daftar pilihan.
- **KONSEP-5.** Besaran BOLEH dinyatakan hanya untuk sifat angka. Arah WAJIB
  dinyatakan untuk setiap sifat angka, dan TIDAK BOLEH untuk sifat lain.

**Berlaku untuk**

- **KONSEP-6.** Sebuah fakta yang menyatakan nilai TIDAK BOLEH memakai sifat
  yang tidak berlaku untuk satu pun jenis subjeknya pada waktu berlaku fakta
  itu, atau untuk induknya, kecuali sifat dasar jenis. Hal yang pada waktu
  itu belum punya jenis tidak punya sifat yang berlaku.
- **KONSEP-7.** Pernyataan bahwa sebuah sifat berlaku untuk sebuah konsep BOLEH
  ditulis oleh siapa pun di modulnya sendiri, dan hanya berlaku bagi
  organisasi yang memasang modul itu.
- **KONSEP-8.** Sifat BOLEH dinyatakan wajib untuk sebuah konsep hanya oleh
  pemilik konsep itu.

**Turunan**

- **KONSEP-9.** Sebuah konsep BOLEH memiliki paling banyak satu induk.
- **KONSEP-10.** Rantai induk TIDAK BOLEH berputar kembali ke konsep asalnya.
- **KONSEP-11.** Setiap sifat yang berlaku untuk induk WAJIB berlaku juga untuk
  turunannya, dan sifat yang wajib di induk WAJIB tetap wajib di turunannya.
- **KONSEP-12.** Hal yang tergolong ke sebuah konsep WAJIB dianggap tergolong
  juga ke semua induknya.

**Jenis dan peran**

- **KONSEP-13.** Peran SEBAIKNYA TIDAK dibuat sebagai konsep yang menjadi jenis
  sebuah hal. Peran SEBAIKNYA dicatat sebagai rujukan dari hal lain.
- **KONSEP-14.** Fakta jenis TIDAK BOLEH diganti atau diakhiri. Fakta jenis
  BOLEH dikoreksi atau ditarik.
- **KONSEP-15.** Sebuah hal SEBAIKNYA memiliki satu jenis. Bila memiliki lebih
  dari satu, jenis-jenisnya TIDAK BOLEH saling turunan.

**Label**

- **KONSEP-16.** Setiap label WAJIB membawa kode bahasa.
- **KONSEP-17.** Untuk setiap bahasa, sebuah konsep, sifat, daftar pilihan,
  atau pilihan WAJIB memiliki paling banyak satu label utama.

**Pemeriksaan per aksi**

- **KONSEP-18.** Setelah semua fakta dalam sebuah aksi diperhitungkan, setiap
  hal yang menjadi subjek fakta dalam aksi itu WAJIB memiliki nilai yang
  berlaku untuk setiap sifat yang wajib bagi jenisnya, pada setiap waktu yang
  disentuh aksi itu untuk hal tersebut (§2.7).
- **KONSEP-19.** Aksi yang tidak memenuhi KONSEP-6, KONSEP-18, atau NILAI-16
  WAJIB ditolak seluruhnya.

**Data pribadi [sementara]**

- **KONSEP-20.** Setiap kartu sifat WAJIB menyatakan apakah nilainya data
  pribadi.

**Perubahan**

- **KONSEP-21.** Perubahan yang mengubah arti menurut §2.9 TIDAK BOLEH dibuat
  pada alamat yang sama.
- **KONSEP-22.** Menjadikan sebuah sifat wajib WAJIB dilaporkan tersendiri oleh
  mesin yang menghitung jenis perubahan.

## 4. Contoh

**Penyewaan alat.**

```
Konsep   rudi/penyewaan/Sewa
Label    Sewa (id) · Rental (en)
Arti     Kesepakatan meminjamkan barang untuk jangka waktu tertentu dengan bayaran.
Induk    uniti/transaksi/Transaksi
Termasuk      sewa tenda 3 hari; sewa mobil dengan sopir selama seminggu
Tidak termasuk  penjualan tenda (barang berpindah pemilik);
                peminjaman gratis antarteman (tanpa bayaran)
Sifat    tanggal_sewa (wajib) · pelanggan (wajib) · uniti/umum/catatan
```

```
Sifat    rudi/penyewaan/pelanggan
Label    Pelanggan (id) · Customer (en)
Arti     Pihak yang menyewa.
Jenis nilai     rujukan → uniti/pihak/Pihak
Banyaknya nilai satu
Data pribadi    tidak (nilainya rujukan; data pribadinya ada di sifat milik Pihak)
```

Rudi juga menambah `nomor_plat` ke `uniti/barang/Barang`, tidak wajib. Toko
lain yang memasang kamus tetapi tidak memasang modul Rudi tidak melihat sifat
itu.

**Klinik.** Konsep `klinik-sehat/rekam/Pasien` tidak dibuat. Ani adalah Orang,
dan perannya sebagai pasien dicatat lewat `RekamMedis R-201 → pasien → Ani`.
Ketika Ani juga bekerja sebagai perawat di klinik itu, ia tetap satu hal, yang
dirujuk oleh `Kontrak K-12 → karyawan → Ani`.

**Sekolah.** Kamus punya konsep `uniti/pendidikan/Kelas`. Sebuah sekolah
menambah sifat `wali_kelas` (rujukan ke Pihak) ke Kelas di modulnya sendiri,
tidak wajib. Sekolah yang ingin wali kelas wajib membuat turunan
`sekolah-bahari/akademik/KelasReguler` dengan induk Kelas, lalu menyatakan
`wali_kelas` wajib untuk turunan itu.

## 5. Bukan contoh

- **Sifat `nama_pelanggan` dan `nama_barang`** yang artinya sama-sama "nama".
  Cukup satu sifat `nama` yang berlaku untuk keduanya.
- **Konsep Pelanggan sebagai jenis Budi.** Pelanggan adalah peran.
- **Konsep dengan dua induk**, misalnya Sewa yang sekaligus turunan Transaksi
  dan turunan Janji.
- **Kartu konsep yang artinya "data sewa"** tanpa menjelaskan apa itu sewa.
- **Sifat tambahan dari pihak lain yang wajib** untuk konsep kamus.
- **Mengubah jenis nilai `harga` dari teks menjadi angka** di alamat yang sama.

## 6. Alasan

- **Sifat berdiri sendiri, dan boleh ditambahkan ke konsep milik orang lain.**
  Isi dari pembuat yang berbeda bisa digabung tanpa saling menyalin, dan setiap
  tambahan tetap jelas pemiliknya.
  ([`keputusan/0017`](../keputusan/0017-sifat-berdiri-sendiri.md))
- **Jenis dan peran dipisah**, supaya satu orang tidak tercatat sebagai
  beberapa hal, dan supaya peran yang datang dan pergi tidak mengubah apa hal
  itu sebenarnya. ([`keputusan/0018`](../keputusan/0018-jenis-dan-peran.md))
- **Satu induk.** Susunan berbentuk pohon mudah dipahami. Bila kelak terbukti
  perlu, membukanya menjadi banyak induk tidak merusak isi yang ada,
  sedangkan arah sebaliknya merusak.
  ([`keputusan/0019`](../keputusan/0019-satu-induk.md))
- **Wajib diperiksa per aksi**, karena fakta dicatat satu per satu tetapi
  kelengkapan hanya bermakna untuk sekumpulan fakta yang dicatat bersama.
  ([`keputusan/0020`](../keputusan/0020-wajib-per-aksi.md))
- **Kartu dengan yang termasuk dan yang tidak termasuk.** Arti sebuah konsep
  paling jelas di batas-batasnya.
  ([`keputusan/0021`](../keputusan/0021-kartu-konsep.md))
- **Tanda data pribadi di setiap sifat**, supaya penghitaman hanya bisa
  menyentuh yang memang pribadi.
  ([`keputusan/0022`](../keputusan/0022-tanda-data-pribadi.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Konsep | `rdfs:Class`, `owl:Class` (W3C) |
| Sifat berdiri sendiri | `rdf:Property` (W3C); properti di schema.org |
| Berlaku untuk | `schema:domainIncludes`; `rdfs:domain` |
| Konsep yang dirujuk | `schema:rangeIncludes`; `rdfs:range` |
| Induk | `rdfs:subClassOf` |
| Label utama dan label lain | `skos:prefLabel` dan `skos:altLabel` (W3C) |
| Arti | `skos:definition` |
| Banyaknya nilai dan wajib | `sh:maxCount` dan `sh:minCount` di SHACL (W3C) |
| Pemeriksaan per aksi | validasi SHACL atas satu kumpulan data |
| Jenis dan peran | pembedaan *kind* dan *role* di OntoClean dan UFO (penelitian ontologi) |
| Data pribadi | *personal data* di GDPR (Uni Eropa) dan hukum pelindungan data serupa di banyak negara; ISO/IEC 29100 |

## 8. Pertanyaan terbuka

1. **Konsep yang tidak boleh menjadi jenis langsung.** Apakah perlu tanda
   untuk konsep yang hanya dipakai lewat turunannya, misalnya Transaksi yang
   selalu berupa Sewa, Penjualan, atau lainnya?
2. **Data pribadi bertingkat [sementara].** Apakah cukup ya/tidak, atau perlu
   tingkat, misalnya data kesehatan yang lebih peka? Menunggu tinjauan hukum.
3. **Celah waktu pada sifat wajib.** KONSEP-18 hanya memeriksa waktu yang
   disentuh sebuah aksi. Apakah perlu pemeriksaan menyeluruh atas seluruh
   riwayat sebuah hal?
