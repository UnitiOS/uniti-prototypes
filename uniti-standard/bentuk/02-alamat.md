# Alamat

Status: draf

## 1. Tujuan

Isi dibuat oleh banyak pembuat yang tidak saling kenal, dan fakta yang dicatat
dengan isi itu disimpan bertahun-tahun. Bentuk alamat memastikan setiap modul,
konsep, dan sifat punya nama yang unik di seluruh ekosistem, tidak pernah
bentrok dengan nama buatan orang lain, dan tidak pernah berubah arti, sehingga
fakta yang menunjuknya tetap bisa dibaca selamanya.

## 2. Definisi

### 2.1 Apa yang diberi alamat

Alamat diberikan kepada **isi**:

| Yang diberi alamat | Contoh |
|---|---|
| **Pemilik** | `rudi` |
| **Modul** | `rudi/penyewaan` |
| **Konsep** | `rudi/penyewaan/Sewa` |
| **Sifat** | `rudi/penyewaan/tanggal_sewa` |
| **Daftar pilihan** | `dewi/jaminan/CaraJaminan` |
| **Pilihan** dalam sebuah daftar pilihan | `dewi/jaminan/uang_tunai` |
| **Aturan hitung**: bantu, syarat, sumbangan | `rudi/penyewaan/tidak_bentrok` |
| **Contoh** | `rudi/penyewaan/sewa_tiga_malam` |
| **Bagian bentuk**, seperti sifat dasar *jenis* | `standar/jenis` |

**Hal tidak diberi alamat.** Hal punya identitas (lihat
[`01-fakta.md`](01-fakta.md) §2.2). Alamat menamai *isi*, identitas menamai
*apa yang dicatat dengan isi itu*.

### 2.2 Susunan alamat

```
‹akar› / ‹pemilik› / ‹modul› / ‹nama›
```

| Bagian | Artinya |
|---|---|
| **‹akar›** **[sementara]** | Awal alamat yang sama untuk seluruh ekosistem. Untuk sementara `https://uniti.example` (§2.5) |
| **‹pemilik›** | Nama pemilik yang terdaftar di ekosistem, misalnya `rudi`, `kemahceria`, `uniti` |
| **‹modul›** | Nama modul milik pemilik itu, misalnya `penyewaan` |
| **‹nama›** | Nama konsep, sifat, daftar pilihan, atau pilihan di dalam modul itu |

Contoh lengkap: `‹akar›/rudi/penyewaan/Sewa`, yang dengan akar sementara
menjadi `https://uniti.example/rudi/penyewaan/Sewa`.

Tiga pemilik dicadangkan oleh standar: **`standar`** untuk bagian-bagian
bentuk, **`uniti`** untuk kamus bersama, dan **`contoh`** untuk isi yang
dibuat hanya sebagai contoh atau latihan.

### 2.3 Alamat tidak memuat versi

Alamat sebuah konsep atau sifat **sama di semua versi modulnya**. Konsep `Sewa`
milik Rudi beralamat sama di versi 1, 2, dan 3, sehingga fakta yang dicatat
dengan versi 1 tetap dikenali di versi 3. Versi yang dipakai saat sebuah fakta
dinyatakan dicatat di fakta itu sendiri (*versi acuan*).

Bila sebuah versi perlu dirujuk, misalnya ketika satu modul memakai modul
lain, rujukannya adalah pasangan **alamat modul dan nomor versi**. Ditulis
untuk manusia sebagai `rudi/penyewaan@v3`.

### 2.4 Huruf yang dipakai

| Bagian | Huruf yang boleh | Contoh |
|---|---|---|
| ‹pemilik› dan ‹modul› | huruf kecil a–z, angka, tanda hubung di tengah | `kemah-ceria`, `penyewaan` |
| ‹nama› konsep dan daftar pilihan | diawali huruf besar, lalu huruf dan angka | `Sewa`, `JanjiTemu`, `CaraBayar` |
| ‹nama› sifat, pilihan, aturan hitung, dan contoh | huruf kecil, angka, garis bawah di tengah | `tanggal_sewa`, `uang_tunai`, `tidak_bentrok` |
| ‹nama› pilihan di daftar kode ([`03-nilai.md`](03-nilai.md) §2.6) | kode dari standar luarnya, persis: huruf Latin dasar dan angka | `IDR`, `kg`, `d` |

Alamat hanya memakai huruf Latin dasar, supaya bisa ditulis, diketik, dan
dibaca oleh sistem mana pun di dunia. Nama dalam bahasa manusia, termasuk
huruf non-Latin, ditulis sebagai **label** (lihat
[`04-konsep.md`](04-konsep.md)), dan label boleh berubah kapan saja.

### 2.5 Akar sementara

Domain untuk akar belum ada. Sampai domain itu ada, akarnya
**`https://uniti.example`**. Akhiran `.example` disediakan khusus untuk contoh
(RFC 2606) dan tidak bisa dimiliki siapa pun, jadi akar ini tidak mungkin
tertukar dengan alamat sungguhan.

Supaya akar bisa diganti tanpa menyentuh isi dan fakta, alamat disimpan dan
ditulis **tanpa akar**, misalnya `rudi/penyewaan/Sewa`. Akar dipasang di
depannya hanya saat alamat ditulis lengkap, misalnya untuk dibuka (ALAMAT-12).
Mengganti akar berarti mengganti satu nilai itu saja.

Akar boleh diganti **satu kali**, sebelum v0.1 menjadi stabil. Sesudah itu
akar tidak pernah berubah lagi, seperti bagian alamat yang lain.

## 3. Aturan

**Susunan**

- **ALAMAT-1.** Setiap modul, konsep, sifat, daftar pilihan, pilihan, aturan
  hitung, dan contoh WAJIB memiliki alamat
  dengan susunan `‹akar›/‹pemilik›/‹modul›/‹nama›`, kecuali alamat pemilik dan
  modul yang berhenti di bagiannya sendiri.
- **ALAMAT-2.** Bagian-bagian alamat WAJIB memakai huruf sesuai §2.4.
- **ALAMAT-3.** Di dalam satu modul, setiap ‹nama› WAJIB unik di antara semua
  konsep, sifat, daftar pilihan, pilihan, aturan hitung, dan contohnya.
- **ALAMAT-4.** Alamat TIDAK BOLEH memuat nomor versi.

**Keunikan dan kepemilikan**

- **ALAMAT-5.** Nama pemilik WAJIB unik di seluruh ekosistem. Cara mendaftarkan
  dan memegangnya diatur di v0.2 ([`keputusan/0048`](../keputusan/0048-kepemilikan-ke-v02.md)).
- **ALAMAT-6.** Hanya pemilik yang BOLEH membuat alamat di bawah namanya.
- **ALAMAT-7.** Nama pemilik `standar`, `uniti`, dan `contoh` dicadangkan, dan
  TIDAK BOLEH didaftarkan oleh pihak lain.

**Permanen**

- **ALAMAT-8.** Alamat yang sudah dibekukan dalam sebuah versi TIDAK BOLEH
  dihapus, dan TIDAK BOLEH dipakai ulang untuk arti lain.
- **ALAMAT-9.** Bila arti sebuah konsep atau sifat berubah secara mendasar, yang
  dibuat WAJIB alamat baru. Alamat lama BOLEH ditandai usang dengan menyebut
  penggantinya ([`07-perubahan.md`](07-perubahan.md)).
- **ALAMAT-10.** Mengganti cara sebuah konsep atau sifat disebut oleh manusia
  WAJIB dilakukan lewat label, bukan dengan mengganti alamatnya.

**Rujukan versi**

- **ALAMAT-11.** Rujukan ke sebuah versi WAJIB berupa alamat modul dan satu
  nomor versi yang persis. Rentang versi ("versi 2 ke atas") TIDAK BOLEH
  dipakai.

**Membuka alamat**

- **ALAMAT-12.** Alamat SEBAIKNYA bisa dibuka, oleh manusia maupun mesin, untuk
  menampilkan kartu isinya: arti, label, pemilik, dan versi-versinya.

**Akar**

- **ALAMAT-13.** Alamat di fakta, modul, dan kamus WAJIB disimpan dan ditulis
  tanpa ‹akar›.
- **ALAMAT-14.** Implementasi WAJIB memperlakukan ‹akar› sebagai satu nilai
  untuk seluruh ekosistem, dan memasangnya hanya saat alamat ditulis lengkap.
- **ALAMAT-15.** **[sementara]** ‹akar› adalah `https://uniti.example`. ‹akar›
  BOLEH diganti satu kali, sebelum v0.1 menjadi stabil. Sesudah itu ‹akar›
  TIDAK BOLEH berubah.

## 4. Contoh

**Penyewaan alat.** Rudi dan pembuat kasir SewaPro sama-sama membuat konsep
bernama `Sewa`. Alamatnya tidak bentrok:

- `‹akar›/rudi/penyewaan/Sewa`
- `‹akar›/sewapro/kasir/Sewa`

Toko yang memakai keduanya tetap tahu persis sewa mana yang dicatat lewat modul
mana.

**Klinik.** Modul `klinik-sehat/jadwal` versi 1 punya konsep `Kunjungan`.
Di versi 4, labelnya diganti dari "Kunjungan" menjadi "Janji temu pasien".
Alamatnya tetap `‹akar›/klinik-sehat/jadwal/Kunjungan`, dan seluruh catatan
kunjungan sejak versi 1 tetap terbaca.

**Kamus bersama.** Konsep pihak dalam kamus: `‹akar›/uniti/pihak/Pihak`.

## 5. Bukan contoh

- **`7f3a9c…` sebagai alamat.** Itu identitas sebuah hal, bukan alamat isi.
- **`‹akar›/rudi/penyewaan/v2/Sewa`.** Alamat tidak memuat versi.
- **`‹akar›/rudi/penyewaan/Penyewaan_Alat`** sebagai pengganti `Sewa` hanya
  karena ingin nama yang lebih jelas. Itu label, bukan alamat baru.
- **Label "Tanggal sewa".** Label adalah nama untuk manusia, bukan alamat.

## 6. Alasan

- **Pemilik di dalam alamat** membuat bentrok nama mustahil, tanpa perlu
  koordinasi antarpembuat.
- **Alamat tanpa versi** membuat data bertahan melewati versi. Arti yang
  berubah mendasar mendapat alamat baru, sehingga satu alamat tidak pernah
  punya dua arti. ([`keputusan/0011`](../keputusan/0011-alamat-dan-identitas.md))
- **Susunan alamat diputuskan sekarang, akarnya kemudian.** Susunan sudah
  mendukung gagasan satu ekosistem dengan semua isinya di bawah satu akar,
  sementara pemegang akar dan lisensinya masih perlu dibahas terpisah.
  ([`keputusan/0010`](../keputusan/0010-susunan-alamat.md))
- **Alamat ditulis tanpa akar**, supaya akar sementara bisa diganti dengan
  domain yang sebenarnya tanpa menyentuh satu fakta pun. ([`keputusan/0055`](../keputusan/0055-dikunci-dalam-bahasa-inggris.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Alamat global yang permanen | IRI (RFC 3987); layanan alamat permanen seperti w3id.org |
| Pemilik di depan nama | nama paket bercakupan, misalnya `@pemilik/nama` di npm, atau nama domain terbalik di Java |
| Versi terpisah dari alamat | *versionIRI* di OWL (W3C) |
| Label terpisah dari alamat | `rdfs:label` dan `skos:prefLabel` (W3C) |

## 8. Pertanyaan terbuka

1. **‹akar› [sementara], syarat sebelum v0.1 stabil.** Domain apa yang
   menggantikan akar sementara (ALAMAT-15), siapa yang memegangnya, dan di
   bawah lisensi apa isi ekosistem dibagikan. Ini bagian dari diskusi tentang Uniti sebagai ekosistem dan
   kekayaan intelektualnya.
2. **Isi pribadi sebuah organisasi.** Apakah modul pribadi memakai akar yang
   sama, atau boleh memakai akar milik organisasi itu sendiri?
3. **Alamat hal lintas organisasi.** Bila fakta dikirim dari satu organisasi ke
   organisasi lain, bagaimana identitas halnya ditulis?
