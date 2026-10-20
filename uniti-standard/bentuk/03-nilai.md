# Nilai

Status: draf

## 1. Tujuan

Nilai adalah isi sebuah fakta: nama, harga, tanggal, atau hal lain yang
dirujuk. Bentuk nilai memastikan setiap nilai punya arti yang sama bagi
pembaca mana pun: angka yang sama dihitung sama, uang tidak tertukar mata
uangnya, dan tanggal tidak bergeser karena zona waktu. Bentuknya sengaja
kecil, supaya semua kebutuhan domain dipenuhi oleh isi, bukan oleh jenis nilai
baru.

## 2. Definisi

### 2.1 Jenis nilai

Daftar jenis nilai adalah bentuk, dan tertutup. Setiap sifat menyatakan tepat
satu jenis nilai ([`04-konsep.md`](04-konsep.md) §2.2).

| Jenis nilai | Alamat | Artinya | Contoh |
|---|---|---|---|
| **Teks** | `standar/teks` | Rangkaian huruf, boleh disertai kode bahasa (§2.5) | "Budi", "Tenda kapasitas 4 orang"@id |
| **Angka** | `standar/angka` | Bilangan pasti, boleh disertai satuan (§2.2, §2.3) | 3; 2,5 kg; 150.000 IDR |
| **Ya/tidak** | `standar/ya_tidak` | Salah satu dari dua: ya atau tidak | ya |
| **Tanggal** | `standar/tanggal` | Satu hari kalender, tanpa jam (§2.4) | 6 Oktober 2026 |
| **Saat** | `standar/saat` | Satu titik waktu yang persis, dengan zona waktunya (§2.4) | 6 Oktober 2026 pukul 09.00 WIB |
| **Pilihan** | `standar/pilihan` | Satu pilihan dari sebuah daftar pilihan (§2.6) | lunas |
| **Rujukan** | `standar/rujukan` | Identitas sebuah hal lain (§2.7) | sewa R1 → Budi |

Uang, berat, panjang, dan lama waktu **bukan** jenis nilai sendiri. Semuanya
ditulis sebagai **angka bersatuan**.

Nilai sifat dasar *jenis* adalah alamat sebuah konsep. Ini khusus untuk sifat
milik bentuk itu, dan bukan jenis nilai yang tersedia untuk isi.

### 2.2 Angka pasti

Angka di bentuk ini selalu **pasti**: ditulis dan dihitung sebagai bilangan
desimal apa adanya, tanpa pembulatan diam-diam. 0,1 + 0,2 sama dengan 0,3
persis. Angka boleh negatif dan boleh memiliki angka di belakang koma.

Pembulatan, misalnya ke rupiah terdekat atau ke dua angka di belakang koma,
adalah **aturan hitung** milik isi ([`06-aturan-hitung.md`](06-aturan-hitung.md)),
bukan bagian dari nilai.

### 2.3 Besaran dan satuan

- **Besaran** adalah macam ukuran: uang, massa, panjang, lama waktu, luas,
  suhu, rasio.
- **Satuan** adalah cara mengukur besaran itu: IDR dan USD untuk uang, kg dan g
  untuk massa, hari dan jam untuk lama waktu.

Sebuah sifat angka **boleh menetapkan satu besaran**. Bila ditetapkan, setiap
nilainya **wajib membawa satuan** dari besaran itu.

| Sifat | Besaran | Nilai yang diterima | Nilai yang ditolak |
|---|---|---|---|
| harga | uang | 150.000 IDR; 10 USD | 5 kg; 150.000 (tanpa satuan) |
| berat | massa | 2,5 kg; 800 g | 2,5 IDR |
| lama sewa | lama waktu | 3 hari; 36 jam | 3 |
| jumlah tamu | — (bilangan murni) | 4 | 4 kg |

Daftar besaran dan satuan adalah **isi**, diambil dari daftar kode baku:
mata uang dari ISO 4217, satuan lain dari UCUM. Daftarnya adalah daftar kode
`uniti/satuan/Satuan` di [`isi/daftar-kode`](../isi/daftar-kode.md). Setiap
satuan adalah pilihan dari daftar kode itu, sehingga
satuan juga bisa menjadi nilai pilihan, misalnya mata uang asal sebuah kurs.

**Tidak ada konversi otomatis.** Mengubah 10 USD menjadi rupiah, atau 36 jam
menjadi hari, adalah aturan hitung. Untuk uang, kursnya sendiri dicatat
sebagai fakta, karena kurs berubah dari hari ke hari.

**Arah.** Setiap sifat angka menyatakan **arah**: apa arti angka positif.

| Arah | Artinya | Contoh |
|---|---|---|
| **Bertambah** | Sebuah perubahan; positif berarti sesudahnya ada lebih banyak | uang diterima, barang masuk, poin didapat |
| **Berkurang** | Sebuah perubahan; positif berarti sesudahnya ada lebih sedikit | uang dibayar, barang keluar, poin dipakai |
| **Tanpa arah** | Sebuah perubahan yang tidak pernah negatif; arahnya dinyatakan oleh sifat lain dari hal yang sama | jumlah sebuah mutasi, dengan sifat lain "masuk" atau "keluar" |
| **Posisi** | Bukan perubahan, melainkan berapa banyak pada satu saat | saldo, harga, nilai ujian, jumlah tamu |

Arah mencegah kesalahan yang paling sering tidak terlihat: angka yang
dijumlahkan dengan tanda terbalik, atau perubahan yang dijumlahkan dengan
posisi. Aturan hitung yang mencampur arah dengan cara yang tidak masuk akal
dilaporkan oleh mesin ([`06-aturan-hitung.md`](06-aturan-hitung.md) §2.10).

### 2.4 Tanggal, saat, dan waktu berlaku

**Tanggal** dan **saat** adalah dua hal yang berbeda:

- **tanggal** adalah satu hari kalender tanpa jam, misalnya hari ulang tahun
  atau tanggal jatuh tempo;
- **saat** adalah satu titik waktu yang persis, dan selalu memuat zona
  waktunya, misalnya jam pembayaran diterima.

Keduanya dipakai di dua tempat:

1. **Sebagai nilai**, sesuai jenis nilai sifatnya.
2. **Sebagai waktu berlaku** sebuah fakta. Waktu berlaku boleh berupa tanggal
   atau saat. Sebuah sifat boleh menetapkan salah satunya; bila tidak
   menetapkan, keduanya boleh dipakai.

Bila tanggal perlu dibandingkan dengan saat, misalnya ketika fakta dengan
waktu berlaku tanggal dibaca pada sebuah saat, tanggal dibaca sebagai **awal
hari itu, menurut zona waktu baku organisasi** yang mencatatnya.

**Waktu dicatat** selalu berupa saat ([`01-fakta.md`](01-fakta.md), FAKTA-15).

Lama waktu, misalnya "3 hari", bukan tanggal atau saat. Ia adalah angka
dengan besaran lama waktu (§2.3).

### 2.5 Teks dan bahasa

Teks boleh disertai **kode bahasa**, misalnya `id` untuk bahasa Indonesia atau
`en` untuk bahasa Inggris, menurut BCP 47.

- Untuk **label** ([`04-konsep.md`](04-konsep.md) §2.6), kode bahasa wajib.
- Untuk nilai biasa, kode bahasa boleh dipakai bila teksnya memang berbahasa,
  misalnya deskripsi barang. Nama orang dan kode tidak punya bahasa.

### 2.6 Daftar pilihan

**Daftar pilihan** adalah sekumpulan pilihan yang diizinkan, misalnya
"cara bayar": tunai, transfer. Daftar pilihan punya alamat sendiri, sehingga
satu daftar bisa dipakai oleh banyak sifat. Setiap **pilihan** juga punya
alamat sendiri ([`02-alamat.md`](02-alamat.md)).

Setiap daftar pilihan punya kartu dengan alamat, label, dan arti, seperti
kartu sifat ([`keputusan/0051`](../keputusan/0051-pelengkap-dari-isi-awal.md)).
Pilihan yang ditulis di dalam daftarnya tidak punya kartu sendiri.

Pemilik daftar menyatakan daftarnya:

| Daftar | Artinya | Contoh |
|---|---|---|
| **Tertutup** | Hanya pemilik daftar yang boleh menambah pilihan, lewat versi baru | daftar mata uang, daftar jenis kelamin di dokumen resmi |
| **Terbuka** | Siapa pun boleh menambah pilihan, di modulnya sendiri | cara bayar, alasan pembatalan |

Pilihan yang ditambahkan ke daftar terbuka milik orang lain tetap beralamat di
modul penambahnya. Contoh: `ani/kasir/qris` masuk ke daftar
`uniti/pembayaran/CaraBayar`. Karena alamatnya memuat pemiliknya, dua orang
yang sama-sama menambah `qris` tidak bertabrakan. Keduanya bisa dihubungkan
dengan jembatan ([`05-hubungan.md`](05-hubungan.md)).

Pilihan tambahan hanya berlaku bagi organisasi yang memasang modul
penambahnya.

**Daftar kode** memuat kode baku dari standar luar, seperti mata uang,
satuan, negara, dan bahasa. Daftar kode selalu tertutup, dan nama pilihannya
adalah kode dari standar luar itu, ditulis persis, termasuk huruf besar dan
kecilnya: `uniti/satuan/IDR` ([`02-alamat.md`](02-alamat.md) §2.4;
[`keputusan/0050`](../keputusan/0050-daftar-kode.md)).

### 2.7 Rujukan

Nilai rujukan adalah **identitas sebuah hal** ([`01-fakta.md`](01-fakta.md)
§2.2), bukan nama atau kode yang bermakna. Sifat rujukan menyebut **konsep
yang dirujuk**, dan hal yang dirujuk wajib tergolong ke konsep itu atau ke
turunannya ([`04-konsep.md`](04-konsep.md) §2.5).

Contoh: sifat `pelanggan` merujuk ke konsep Pihak. Nilainya adalah identitas
Budi, yang jenisnya Orang, dan Orang adalah turunan dari Pihak.

## 3. Aturan

**Jenis nilai**

- **NILAI-1.** Setiap nilai WAJIB salah satu dari tujuh jenis nilai di §2.1.
- **NILAI-2.** Setiap nilai WAJIB sesuai dengan jenis nilai sifatnya.
- **NILAI-3.** Daftar jenis nilai TIDAK BOLEH ditambah oleh isi. Kebutuhan
  domain WAJIB dipenuhi dengan jenis nilai yang ada, ditambah satuan, daftar
  pilihan, atau konsep.

**Angka**

- **NILAI-4.** Angka WAJIB disimpan dan dihitung sebagai bilangan pasti. Angka
  TIDAK BOLEH dibulatkan kecuali oleh aturan hitung yang menyatakannya.
- **NILAI-5.** Bila sifat angka menetapkan besaran, setiap nilainya WAJIB
  membawa satuan dari besaran itu. Bila tidak menetapkan besaran, nilainya
  TIDAK BOLEH membawa satuan.
- **NILAI-6.** Besaran dan satuan WAJIB diambil dari daftar kode. Mata uang
  WAJIB memakai kode ISO 4217.
- **NILAI-7.** Konversi antarsatuan TIDAK BOLEH dilakukan diam-diam. Konversi
  WAJIB berupa aturan hitung.

**Waktu**

- **NILAI-8.** Saat WAJIB memuat zona waktunya. Saat tanpa zona waktu TIDAK
  BOLEH dicatat.
- **NILAI-9.** Waktu berlaku WAJIB berupa tanggal atau saat. Bila sifatnya
  menetapkan salah satu, waktu berlaku fakta dengan sifat itu WAJIB memakai
  yang ditetapkan.
- **NILAI-10.** Setiap organisasi yang mencatat fakta WAJIB memiliki satu zona
  waktu baku. Tanggal yang dibandingkan dengan saat WAJIB dibaca sebagai awal
  hari menurut zona waktu baku itu.

**Teks**

- **NILAI-11.** Kode bahasa, bila dipakai, WAJIB mengikuti BCP 47.

**Pilihan**

- **NILAI-12.** Setiap daftar pilihan WAJIB dinyatakan terbuka, tertutup, atau
  daftar kode. Daftar kode berlaku seperti daftar tertutup.
- **NILAI-13.** Pilihan TIDAK BOLEH ditambahkan oleh pihak lain ke daftar yang
  tertutup.
- **NILAI-14.** Nilai pilihan WAJIB berupa alamat sebuah pilihan yang masuk ke
  daftar yang dipakai sifatnya, dari modul yang dipasang.
- **NILAI-15.** Daftar yang tertutup BOLEH dibuka di versi berikutnya. Daftar
  yang terbuka TIDAK BOLEH ditutup. Daftar kode TIDAK BOLEH dibuka.
- **NILAI-19.** Setiap daftar pilihan WAJIB memiliki kartu dengan alamat,
  label, dan arti.

**Rujukan**

- **NILAI-16.** Nilai rujukan WAJIB berupa identitas sebuah hal, dan hal itu
  WAJIB tergolong ke konsep yang dirujuk sifatnya, atau ke turunannya, pada
  waktu berlaku fakta rujukan itu, menurut apa yang diketahui saat aksi
  dicatat. Aturan ini hanya untuk fakta yang menyatakan nilai.

**Arah**

- **NILAI-17.** Setiap sifat angka WAJIB menyatakan satu arah: bertambah,
  berkurang, tanpa arah, atau posisi.
- **NILAI-18.** Nilai sifat yang arahnya tanpa arah TIDAK BOLEH negatif.

## 4. Contoh

**Penyewaan alat, dua mata uang.** Toko Kemah Ceria menyewakan tenda kepada
turis.

| Fakta | Subjek | Sifat | Nilai |
|---|---|---|---|
| f1 | sewa R7 | harga | 450.000 IDR |
| f2 | sewa R8 | harga | 30 USD |
| f3 | kurs USD 7 Okt | nilai tukar | 16.250 IDR |

Sifat `harga` menetapkan besaran uang, jadi kedua sewa memakai sifat yang
sama. Laporan pendapatan dalam rupiah menghitung R8 lewat aturan hitung yang
memakai f3. f3 adalah fakta biasa, dengan asal-usulnya sendiri.

**Klinik, tanggal dan saat.**
- Sifat `tanggal_lahir` pasien bernilai tanggal: 12 Maret 1990.
- Sifat `waktu_datang` bernilai saat: 6 Oktober 2026 pukul 08.47 WITA.
- Harga konsultasi baru berlaku sejak **tanggal** 1 November. Klinik di
  Makassar memakai zona waktu baku WITA, jadi pembayaran pukul 00.30 WITA
  tanggal 1 November sudah memakai harga baru.

**Sekolah, daftar terbuka.** Kamus menyediakan daftar terbuka
`uniti/pendidikan/AlasanTidakHadir`: sakit, izin. Sebuah sekolah di daerah
pesisir menambah `sekolah-bahari/absensi/melaut` di modulnya sendiri. Sekolah
lain tidak melihat pilihan itu kecuali memasang modul tersebut.

## 5. Bukan contoh

- **Jenis nilai "uang".** Uang adalah angka dengan besaran uang.
- **"150000" untuk harga** tanpa satuan, padahal sifatnya menetapkan besaran
  uang.
- **Angka perkiraan biner** yang membuat 0,1 + 0,2 menjadi 0,30000000000000004.
- **"2026-10-06 09:00"** sebagai saat. Zona waktunya tidak disebut.
- **Nama pelanggan "Budi" sebagai nilai rujukan.** Rujukan adalah identitas,
  bukan nama.
- **Nilai ya/tidak "tidak diketahui".** Bila sesuatu tidak diketahui, tidak ada
  faktanya.

## 6. Alasan

- **Tujuh jenis nilai, uang dan ukuran sebagai angka bersatuan.** Daftar yang
  kecil jarang salah dan tidak perlu bertambah. Semua ukuran memakai satu cara
  yang sama. ([`keputusan/0013`](../keputusan/0013-jenis-nilai.md))
- **Besaran di sifat, satuan di nilai.** Mesin tetap bisa menolak nilai yang
  tidak masuk akal, sementara satu sifat bisa dipakai untuk mata uang atau
  satuan apa pun. ([`keputusan/0014`](../keputusan/0014-besaran-dan-satuan.md))
- **Arah wajib untuk setiap angka.** Percobaan sebelumnya menunjukkan bahwa
  angka yang salah tanpa terlihat paling sering berasal dari arti tanda yang
  tidak pernah ditulis. ([`keputusan/0027`](../keputusan/0027-arah-angka.md))
- **Tanggal dan saat dipisah**, dengan zona waktu baku organisasi, supaya
  "berlaku sejak 1 November" berarti sama bagi semua pembaca.
  ([`keputusan/0015`](../keputusan/0015-tanggal-dan-saat.md))
- **Daftar terbuka atau tertutup.** Pemilik daftar tetap memegang daftarnya,
  sementara orang lain bisa menambah tanpa meminta izin dan tanpa bertabrakan.
  ([`keputusan/0016`](../keputusan/0016-daftar-pilihan.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Jenis nilai | tipe data XML Schema: `xsd:string`, `xsd:decimal`, `xsd:boolean`, `xsd:date`, `xsd:dateTime` |
| Angka pasti | `xsd:decimal`; bukan bilangan biner IEEE 754 |
| Besaran dan satuan | *quantity kind* dan *unit* di QUDT; satuan UCUM; UN/ECE Rec. 20 |
| Mata uang | ISO 4217 |
| Tanggal dan saat | ISO 8601; RFC 3339 untuk saat dengan zona waktu |
| Teks berbahasa | `rdf:langString`; kode bahasa BCP 47 |
| Daftar pilihan | `skos:ConceptScheme` (W3C) |

## 8. Pertanyaan terbuka

1. **Satuan buatan sendiri.** Usaha sering memakai satuan seperti "dus" atau
   "paket" yang isinya berbeda-beda. Apakah satuan seperti ini boleh dibuat
   sebagai isi, dan bagaimana hubungannya dengan satuan baku?
2. **Ketelitian angka.** Apakah sifat boleh menetapkan jumlah angka di belakang
   koma, misalnya mengikuti ketelitian setiap mata uang di ISO 4217?
3. **Organisasi dengan beberapa zona waktu.** Bila cabang-cabang sebuah
   organisasi berada di Jakarta (UTC+7) dan Tokyo (UTC+9), zona waktu baku
   mana yang dipakai, dan
   bagaimana zona waktu baku dicatat dan diubah?
4. **Batas nilai.** Apakah batas seperti "minimal 0" atau "maksimal 100
   karakter" bagian dari sifat, atau dinyatakan sebagai aturan? Batas angka
   kini bisa ditulis sebagai syarat ([`06-aturan-hitung.md`](06-aturan-hitung.md)
   §2.12); untuk panjang teks belum ada operasinya.
5. **Pilihan berurutan.** Apakah daftar pilihan boleh menyatakan urutan,
   misalnya rendah, sedang, tinggi, supaya bisa dibandingkan?
6. **Rujukan ke hal di organisasi lain.** Bergantung pada pertanyaan terbuka
   tentang identitas hal lintas organisasi ([`01-fakta.md`](01-fakta.md) §8).
