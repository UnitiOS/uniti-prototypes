# Ekosistem, kepemilikan, dan tata kelola

Status: **bahan kajian**. Bukan standar, bukan keputusan.
Dibuka: 2026-10-19

> Dokumen ini bahan riset, bahan pertimbangan, dan bahan pertemuan. Isinya
> menyangkut hukum, birokrasi, tata kelola, dan kepemilikan, yang harus
> diputuskan bersama pihak lain dan diperiksa ahli hukum. Dokumen ini
> menggantikan `bentuk/09-kepemilikan.md` sampai topik-topiknya diputuskan.
>
> **Cakupan hukum.** Ekosistem ini kemungkinan besar tidak berjalan dan tidak
> berpusat di satu negara. Karena itu rujukan hukum di sini memakai kerangka
> internasional: perjanjian dan model hukum internasional, standar ISO, dan
> aturan yang menjadi acuan banyak negara. Hukum satu negara hanya disebut
> sebagai contoh, dan hukum yang benar-benar berlaku bergantung pada di mana
> pemegang ekosistem didirikan (A1) dan di mana pemakainya berada.

---

## 1. Latar

Uniti dibayangkan sebagai **ekosistem tersendiri**: satu ruang tempat standar,
kamus bersama, modul buatan banyak pihak, dan perangkat lunak saling bertemu.
Segala sesuatu di dalamnya dipandang sebagai kekayaan intelektual milik
ekosistem itu.

Standar yang sudah ditulis sampai tahap 3 sudah bergantung pada beberapa hal
yang hanya bisa dijawab oleh tata kelola ekosistem:

| Bagian standar | Yang dibutuhkannya |
|---|---|
| ‹akar› di [`02-alamat`](../bentuk/02-alamat.md) **[sementara]** | Siapa pemegang domain, dan janji bahwa akar tidak pernah berubah |
| Nama pemilik unik (ALAMAT-5, ALAMAT-7) | Siapa yang mendaftarkan nama, dan dengan aturan apa |
| Tanpa hapus, alamat permanen (UBAH-6, ALAMAT-8) | Hak ekosistem untuk terus menyimpan versi yang sudah diterbitkan |
| Usang dan ditarik dicatat (UBAH-8) | Catatan milik ekosistem yang dipercaya semua pihak |
| Penghitaman dan data pribadi **[sementara]** | Tinjauan hukum pelindungan data |
| "Mengikuti standar" ([`00-prinsip`](../00-prinsip.md) §7) | Siapa yang berhak menyatakan sesuatu mengikuti atau bersertifikat |

## 2. Peta: apa saja yang ada di dalam ekosistem

| Bagian | Contoh | Pertanyaan pokoknya |
|---|---|---|
| **Standar** | dokumen bentuk | Siapa pemiliknya, siapa yang boleh mengubahnya, siapa yang boleh memakainya |
| **Kamus** | `uniti/pihak/Pihak` | Sama seperti standar, ditambah: bebaskah alamatnya dipakai untuk mencatat? |
| **Akar dan nama pemilik** | `‹akar›/rudi` | Siapa pemegang akar, siapa yang membagikan nama |
| **Modul buatan pihak lain** | `rudi/penyewaan` | Milik siapa, dan hak apa yang dimiliki ekosistem atasnya |
| **Fakta atau data organisasi** | sewa-sewa milik Rudi | Milik siapa, dan siapa yang bertanggung jawab secara hukum |
| **Perangkat lunak** | implementasi Uniti, alat pemeriksa | Lisensi apa |
| **Nama dan merek "Uniti"** | "Bersertifikat Uniti" | Siapa yang boleh memakai nama itu |

**Tiga arti "milik".** Kata "milik ekosistem" bisa berarti:

1. **memiliki**: hak ciptanya ada di tangan ekosistem;
2. **mengendalikan**: ekosistem yang membuat aturan main, walau tidak memiliki;
3. **berhak memakai**: pemiliknya memberi ekosistem izin, misalnya izin
   selamanya untuk menyimpan dan menampilkan.

Ketiganya tidak harus berlaku sama untuk setiap bagian di atas. Memilih arti
yang tepat untuk setiap bagian adalah inti kajian ini (topik B1).

## 3. Ringkasan keputusan yang perlu diambil

**Kapan perlu diputuskan:**
- **v0.1**: sebelum Standar Uniti v0.1 dibekukan dan diterbitkan;
- **buka**: sebelum ekosistem dibuka untuk pihak luar (pihak lain mulai
  membuat modul atau mendaftarkan nama);
- **nanti**: bisa menunggu, karena tidak mengubah bentuk standar.

| No | Keputusan | Kapan | Bergantung pada |
|---|---|---|---|
| A1 | Siapa pemegang ekosistem secara hukum, dan di yurisdiksi mana | v0.1 | — |
| A2 | Siapa yang boleh mengubah standar dan kamus, dan bagaimana caranya | buka | A1 |
| A3 | Cara menjaga kepercayaan bahwa ekosistem netral | buka | A1, B5 |
| B1 | Arti "milik ekosistem" untuk setiap bagian | v0.1 | — |
| B2 | Lisensi dokumen standar | v0.1 | A1, B1 |
| B3 | Lisensi kamus, dan bebasnya memakai alamat kamus | v0.1 | A1, B1 |
| B4 | Hak atas modul buatan pihak lain | buka | B1 |
| B5 | Lisensi perangkat lunak | buka | model bisnis (E1) |
| B6 | Aturan kontribusi | buka | A1, B2, B3 |
| B7 | Merek dan sertifikasi | buka | A1 |
| B8 | Kebijakan paten | buka | A1, B6 |
| C1 | ‹akar›: domain dan pemegangnya | **v0.1** | A1 |
| C2 | Aturan pendaftaran nama pemilik | buka | A1, A2 |
| C3 | Modul pribadi: akar yang sama atau sendiri | v0.1 | C1 |
| C4 | Catatan milik ekosistem (pendaftaran, usang, ditarik) | buka | A1, C1 |
| D1 | Kepemilikan dan tanggung jawab atas data organisasi | v0.1 | — |
| D2 | Penghitaman dan data pribadi | buka | tinjauan hukum |
| D3 | Nilai hukum catatan sebagai bukti | nanti | tinjauan hukum |
| D4 | Data lintas negara | buka | A1, D1 |
| E1 | Model bisnis | buka | — |
| E2 | Modul berbayar | nanti | B4, E1 |
| E3 | Biaya pendaftaran dan sertifikasi | nanti | C2, B7 |
| E4 | Pendanaan pemegang ekosistem | nanti | A1 |

**Urutan yang disarankan.** A1 → B1 → C1 dan D1 → B2 dan B3 → C3. Enam topik
ini cukup untuk membekukan v0.1. Topik lain bisa dibahas sambil ekosistem
disiapkan untuk dibuka.

---

## 4. Topik A: pemegang dan tata kelola

### A1. Siapa pemegang ekosistem secara hukum

**Pertanyaan.** Siapa yang secara hukum memegang standar, kamus, akar, dan
merek: pribadi, perusahaan, yayasan, atau gabungan? Dan di **yurisdiksi** mana
badan itu didirikan?

**Kenapa penting.**
- Akar alamat harus bertahan lebih lama dari siapa pun. Bila pemegangnya
  pribadi, akar bisa hilang bersama satu orang (sakit, meninggal, berpindah
  minat).
- Hanya pemegang yang sah yang bisa mendaftarkan merek, menandatangani
  perjanjian kontributor, dan memberi lisensi.
- Perusahaan lebih percaya pada standar yang tidak dikuasai satu pesaingnya.
- Yurisdiksi tempat badan didirikan menentukan hukum mana yang mengatur
  lisensi, merek, kontrak kontributor, dan sengketa. Pihak dari negara lain
  lebih mudah ikut bila yurisdiksinya dikenal dan dipercaya secara
  internasional.

**Pilihan.**

| Pilihan | Kelebihan | Kekurangan |
|---|---|---|
| Pribadi | Cepat, tanpa biaya | Rapuh; sulit dipercaya pihak besar |
| Perusahaan | Bisa bergerak cepat, bisa mencari pendanaan | Dianggap tidak netral bila juga menjual implementasi |
| Yayasan atau badan nirlaba | Netral, bertahan lama, cocok untuk standar | Lebih lambat; aturannya membatasi pembagian keuntungan |
| Perkumpulan anggota | Anggota ikut memutuskan | Pengambilan keputusan lebih rumit |
| Perusahaan dulu, lalu yayasan | Cepat sekarang, netral kelak | Pemindahan perlu direncanakan dan ditulis sejak awal |
| Bergabung dengan yayasan yang sudah ada | Langsung netral dan dipercaya | Kendali berkurang; biasanya untuk proyek yang sudah besar |

**Bergantung.** Hampir semua topik lain.

**Bahan riset.**
- Bentuk dan yurisdiksi yang biasa dipakai badan standar dan open source:
  - Amerika Serikat: Linux Foundation (perkumpulan dagang nirlaba), Apache
    Software Foundation dan Python Software Foundation (nirlaba amal);
  - Belgia: Eclipse Foundation (pindah ke sana pada 2021, antara lain supaya
    lebih netral secara global);
  - Swiss: yayasan (*Stiftung*) dan perkumpulan (*Verein*), yang sering dipakai
    proyek internasional;
  - Belanda: *stichting*.
- Contoh pemindahan proyek dari perusahaan ke yayasan: Kubernetes (dari Google
  ke CNCF), GraphQL (dari Facebook ke GraphQL Foundation).
- Wadah siap pakai untuk spesifikasi terbuka, tanpa mendirikan badan sendiri:
  Joint Development Foundation (di bawah Linux Foundation).
- Contoh badan standar internasional: W3C, HL7 (pemilik FHIR), GS1, IETF.
- Bertanya ke konsultan hukum korporasi internasional: yurisdiksi dan bentuk
  badan apa yang bisa memegang merek, domain, dan hak cipta sekaligus, dan
  bagaimana memindahkannya ke yayasan kelak.

**Catatan awal.** Badan hukum sejak awal, bukan pribadi. Ada rencana tertulis
bahwa standar, kamus, dan akar dipindahkan ke badan yang netral ketika
ekosistemnya sudah besar.

### A2. Siapa yang boleh mengubah standar dan kamus

**Pertanyaan.** Bagaimana sebuah perubahan diusulkan, dibahas, diputuskan, dan
diterbitkan, untuk bentuk dan untuk kamus?

**Kenapa penting.**
- Bentuk dirancang hampir tidak pernah berubah. Cara mengubahnya harus jelas
  dan sulit disalahgunakan.
- Kamus akan terus bertambah. Bila hanya satu orang yang memutuskan, kamus
  tidak akan bisa mengikuti kebutuhan banyak domain.
- Pihak luar mau berkontribusi bila tahu usulannya akan ditimbang dengan adil.

**Pilihan.**

| Pilihan | Kelebihan | Kekurangan |
|---|---|---|
| Satu pemutus (pendiri) | Cepat, arahnya konsisten | Bergantung pada satu orang; kurang dipercaya pihak luar |
| Dewan kecil | Seimbang, masih cukup cepat | Perlu aturan pemilihan anggota |
| Proses usulan terbuka, diputuskan dewan | Transparan, setiap alasan tercatat | Lebih lambat |
| Berbeda untuk bentuk dan kamus | Bentuk dijaga ketat, kamus bisa lebih lincah | Dua proses yang harus dijaga |

**Bergantung.** A1. Juga [`keputusan/`](../keputusan/README.md), yang sudah
menjadi cikal bakal catatan proses ini.

**Bahan riset.**
- Proses usulan di proyek lain: PEP (Python), RFC (Rust), proses W3C, proses
  IETF, pemungutan suara (*ballot*) di HL7.
- Cara schema.org mengelola kosakatanya bersama komunitas.

**Catatan awal.** Bentuk dan kamus kemungkinan butuh proses yang berbeda
ketatnya.

### A3. Menjaga kepercayaan bahwa ekosistem netral

**Pertanyaan.** Bila pemegang ekosistem juga menjual implementasi, bagaimana
pihak lain yakin bahwa standar tidak diarahkan untuk menguntungkan
implementasinya sendiri?

**Kenapa penting.** Perusahaan lain hanya mau membuat implementasi atau modul
bila yakin aturan mainnya adil. Tanpa itu, ekosistem hanya berisi satu vendor.

**Pilihan.** Pemisahan badan (standar di yayasan, produk di perusahaan); dewan
yang beranggotakan pihak luar; janji tertulis bahwa standar tidak pernah
memihak implementasi tertentu; uji kesesuaian yang terbuka untuk semua.

**Bergantung.** A1, B5, B7.

**Bahan riset.** Hubungan perusahaan pendiri dengan yayasan tempat proyeknya
dipindahkan, misalnya Google dengan CNCF, atau Facebook dengan GraphQL
Foundation.

---

## 5. Topik B: kekayaan intelektual

### B1. Arti "milik ekosistem" untuk setiap bagian

**Pertanyaan.** Untuk setiap bagian di §2, ekosistem memiliki, mengendalikan,
atau berhak memakai?

**Kenapa penting.**
- Bila ekosistem mengambil kepemilikan atas modul dan data pihak lain,
  perusahaan tidak akan mau ikut.
- Bila ekosistem tidak memiliki apa-apa, ia tidak punya pegangan untuk menjaga
  standar, akar, dan nama.

**Pilihan.**

| Pilihan | Artinya |
|---|---|
| Semua dimiliki ekosistem | Termasuk modul buatan pihak lain |
| Inti dimiliki, sisanya dengan izin | Standar, kamus, akar, dan merek dimiliki; modul tetap milik pembuatnya, dengan izin selamanya untuk ekosistem |
| Semua milik masing-masing | Ekosistem hanya tempat |

**Bergantung.** B2 s.d. B4, D1.

**Bahan riset.** Bagaimana toko aplikasi, registri paket (npm, PyPI, Maven
Central), dan registri kode (GS1 untuk kode batang) mengatur hak atas isi yang
dititipkan kepada mereka.

**Catatan awal.** Pilihan kedua: ekosistem memiliki intinya dan mengendalikan
aturan mainnya, tetapi tidak mengambil hasil karya dan data pihak lain.

### B2. Lisensi dokumen standar

**Pertanyaan.** Dengan izin apa orang lain boleh membaca, menyalin,
menerjemahkan, dan memakai dokumen standar?

**Kenapa penting.**
- Standar yang tidak boleh disalin tidak akan dipakai luas.
- Standar yang boleh diubah dan diterbitkan ulang dengan nama yang sama bisa
  pecah menjadi beberapa "Standar Uniti" yang berbeda.

**Pilihan.**

| Pilihan | Artinya | Catatan |
|---|---|---|
| CC BY 4.0 | Bebas dipakai, disalin, diubah, asal menyebut sumber | Paling umum untuk standar terbuka |
| CC BY-ND 4.0 | Sama, tetapi tidak boleh diubah | Terjemahan oleh pihak lain jadi sulit |
| CC0 | Diserahkan ke domain publik | Ekosistem tidak lagi memegang hak cipta |
| Semua hak dilindungi | Perlu izin | Bertentangan dengan arah open source |

**Bergantung.** A1, B1, B7 (nama "Standar Uniti" bisa dilindungi lewat merek,
terpisah dari lisensi teksnya).

**Bahan riset.** Lisensi dan merek FHIR (HL7), lisensi dokumen W3C, lisensi
schema.org, dan pilihan lisensi Creative Commons. Creative Commons versi 4.0
dirancang berlaku internasional, tanpa versi khusus per negara.

**Catatan awal.** Teks berlisensi CC BY 4.0, sedangkan nama "Standar Uniti"
dilindungi lewat merek.

### B3. Lisensi kamus, dan bebasnya memakai alamat kamus

**Pertanyaan.** Dengan izin apa kamus boleh dipakai, dan apakah mencatat fakta
dengan alamat kamus memerlukan izin atau penyebutan sumber?

**Kenapa penting.** Alamat kamus akan muncul di data setiap organisasi yang
memakainya. Bila setiap pemakaian harus menyebut sumber atau meminta izin,
kamus tidak praktis dipakai, dan perusahaan akan menghindarinya.

**Pilihan.** Sama seperti B2, ditambah satu pernyataan terpisah tentang
pemakaian alamat.

**Bergantung.** A1, B1.

**Bahan riset.** Lisensi kosakata yang dipakai luas di data: schema.org,
Dublin Core, daftar kode ISO (yang sebagian tidak bebas), UCUM.

**Catatan awal.** Kamus berlisensi seperti standar, ditambah pernyataan tegas
bahwa memakai alamat dan konsep kamus untuk mencatat fakta selalu bebas, tanpa
izin dan tanpa menyebut sumber.

### B4. Hak atas modul buatan pihak lain

**Pertanyaan.** Siapa pemilik modul seperti `rudi/penyewaan`, dan hak apa yang
diberikan pembuatnya kepada ekosistem dan kepada pemakai lain?

**Kenapa penting.**
- Standar menyatakan alamat permanen dan tanpa hapus (UBAH-6, ALAMAT-8). Itu
  hanya mungkin bila ekosistem berhak terus menyimpan dan menyediakan versi
  yang sudah diterbitkan, bahkan bila pembuatnya berubah pikiran.
- Pembuat perlu tahu apakah modulnya bisa dipakai pesaing, dijual, atau
  disalin.

**Hal yang perlu diputuskan.**
1. Siapa pemiliknya: pembuat atau ekosistem.
2. Izin apa yang wajib diberikan pembuat kepada ekosistem saat menerbitkan,
   misalnya izin selamanya untuk menyimpan, menampilkan, dan menyediakan.
3. Apakah pembuat bebas memilih lisensi untuk pemakai lain, atau ada pilihan
   baku.
4. Apakah modul boleh pribadi (tidak diterbitkan sama sekali).
5. **Pengecualian hukum**: apa yang terjadi bila sebuah modul melanggar hak
   cipta pihak lain, atau ada putusan pengadilan. Misalnya isinya
   disembunyikan, tetapi alamat dan riwayatnya tetap ada.
6. Apa yang terjadi bila pemilik modul bubar atau tidak bisa dihubungi.

**Bergantung.** B1, C2, C4, E2.

**Bahan riset.** Aturan registri paket (npm, PyPI, crates.io) tentang
penghapusan dan sengketa; kasus "left-pad" di npm (2016) sebagai contoh akibat
penghapusan paket; ketentuan toko aplikasi.

**Catatan awal.** Modul milik pembuatnya; izin selamanya untuk ekosistem
diberikan saat menerbitkan; modul pribadi boleh; pengecualian hukum
menyembunyikan isi tanpa menghapus alamat.

### B5. Lisensi perangkat lunak

**Pertanyaan.** Dengan lisensi apa implementasi Uniti dan alat-alat
pendukungnya diterbitkan?

**Kenapa penting.**
- Uniti pada dasarnya open source. Lisensinya menentukan siapa yang bisa
  memakai, mengubah, dan menjual ulang.
- Lisensinya juga menentukan model bisnis yang mungkin (E1).

**Pilihan.**

| Pilihan | Artinya | Cocok bila |
|---|---|---|
| Apache 2.0 | Bebas, termasuk dipakai dalam produk tertutup; memuat izin paten | Prioritasnya adopsi seluas mungkin |
| MIT | Bebas, sangat singkat; tanpa izin paten | Alat kecil |
| AGPL-3.0 | Bebas, tetapi siapa pun yang menjalankannya sebagai layanan wajib membuka perubahannya | Ingin melindungi diri dari pihak yang menjual ulang sebagai layanan |
| Source-available (BSL, FSL) | Kode terlihat, tetapi pemakaian komersial dibatasi; bukan open source menurut OSI | Prioritasnya melindungi bisnis |
| Gabungan | Misalnya alat pendukung dengan Apache, implementasi utama dengan AGPL | Ingin keduanya |

**Bergantung.** E1, A3.

**Bahan riset.** Daftar lisensi OSI; perpindahan lisensi Elastic, MongoDB,
HashiCorp, dan Redis beserta reaksi komunitasnya; model "open core".

**Catatan awal.** Alat pendukung standar (pemeriksa, pustaka pembaca) dengan
Apache 2.0, supaya siapa pun bisa membuat implementasi. Implementasi utama
bergantung pada model bisnis.

### B6. Aturan kontribusi

**Pertanyaan.** Bila pihak luar menyumbang ke standar, kamus, atau perangkat
lunak, hak apa yang diberikan atas sumbangannya?

**Kenapa penting.** Tanpa aturan, setiap sumbangan tetap milik penyumbangnya.
Ekosistem lalu tidak bisa mengganti lisensi, memindahkan ke yayasan, atau
membela isinya di pengadilan tanpa meminta izin satu per satu.

**Pilihan.**

| Pilihan | Artinya |
|---|---|
| CLA, berupa izin | Penyumbang memberi ekosistem izin luas atas sumbangannya; hak cipta tetap pada penyumbang |
| CLA, berupa pengalihan | Hak cipta berpindah ke ekosistem |
| DCO | Penyumbang hanya menyatakan berhak menyumbang; sumbangan berlisensi sama dengan proyeknya |

**Bergantung.** A1, B2, B3, B5, B8.

**Bahan riset.** Apache ICLA; Developer Certificate of Origin; perjanjian
kontributor Google dan Eclipse. Perlu dicek apakah perjanjian kontributor bisa
ditegakkan untuk penyumbang dari negara yang berbeda-beda, dan hukum negara
mana yang disebut di dalamnya.

**Catatan awal.** CLA berupa izin, supaya ekosistem bisa mengelola isinya
jangka panjang tanpa mengambil hak cipta penyumbang.

### B7. Merek dan sertifikasi

**Pertanyaan.** Siapa yang boleh memakai nama "Uniti", dan siapa yang boleh
menyatakan sebuah perangkat lunak atau isi "mengikuti" atau "bersertifikat"
Standar Uniti?

**Kenapa penting.** Untuk standar yang terbuka, merek adalah alat kendali yang
paling kuat. Teksnya boleh disalin siapa pun, tetapi hanya pemegang merek yang
menentukan apa yang boleh disebut "Uniti".

**Hal yang perlu diputuskan.**
1. Pendaftaran merek "Uniti", di kelas apa, dan di negara atau wilayah mana.
2. Tingkat klaim, misalnya "mengikuti" (dinyatakan sendiri setelah lulus uji
   terbuka) dan "bersertifikat" (diberikan ekosistem).
3. Siapa yang membuat dan menjaga uji kesesuaian.

**Bergantung.** A1, B2, [`00-prinsip`](../00-prinsip.md) §7.

**Bahan riset.**
- Sistem Madrid (WIPO): satu permohonan merek untuk banyak negara sekaligus.
- Klasifikasi Nice: kelas barang dan jasa, misalnya kelas 9 (perangkat lunak)
  dan kelas 42 (layanan perangkat lunak).
- Pemeriksaan apakah nama "Uniti" sudah dipakai pihak lain, misalnya lewat
  WIPO Global Brand Database.
- Program "Certified Kubernetes"; aturan merek FHIR dan Linux.

**Catatan awal.** Daftarkan merek; "mengikuti" boleh dinyatakan sendiri bila
lulus uji kesesuaian yang terbuka; "bersertifikat" hanya diberikan ekosistem.

### B8. Kebijakan paten

**Pertanyaan.** Bagaimana mencegah penyumbang atau pemakai mengklaim paten atas
sesuatu yang menjadi bagian standar, lalu menagih pemakai lain?

**Kenapa penting.** Standar yang mengandung paten berbayar akan dihindari
perusahaan.

**Pilihan.** Kebijakan bebas royalti seperti di W3C; izin paten di dalam
lisensi (Apache 2.0 sudah memuatnya); atau tanpa kebijakan.

**Bergantung.** A1, B5, B6.

**Bahan riset.** W3C Patent Policy; izin paten di Apache 2.0.

---

## 6. Topik C: alamat dan nama

### C1. ‹akar›: domain dan pemegangnya

**Pertanyaan.** Domain apa yang menjadi awal semua alamat, siapa pemegangnya,
dan bagaimana menjamin domain itu tidak pernah berubah?

**Kenapa penting.**
- Setiap fakta di setiap organisasi menunjuk alamat. Bila akarnya berubah,
  semua alamat berubah, dan itu bertentangan dengan seluruh standar.
- Ini **syarat sebelum v0.1 dibekukan** ([`keputusan/0010`](../keputusan/0010-susunan-alamat.md)).

**Pilihan.**

| Pilihan | Kelebihan | Kekurangan |
|---|---|---|
| Domain milik ekosistem, subdomain khusus alamat (misalnya `id.‹domain›`) | Kendali penuh, sejalan dengan merek | Harus dijaga selamanya: perpanjangan, keamanan |
| Layanan alamat permanen yang netral (misalnya `w3id.org/uniti`) | Bertahan walau pemegangnya berubah | Bergantung pada layanan pihak lain; kurang mencerminkan merek |
| Domain milik ekosistem, dengan cadangan di layanan netral | Kendali dan ketahanan | Dua hal yang dijaga |

Pilihan **akhiran domain** juga penting:

| Akhiran | Contoh | Catatan |
|---|---|---|
| Umum (gTLD) | `.org`, `.dev`, `.net` | Diatur ICANN, tidak terikat satu negara |
| Negara (ccTLD) | `.id`, `.io`, `.ai` | Tunduk pada aturan dan keadaan negara itu. Masa depan `.io` sempat dipertanyakan pada 2024 karena perubahan status wilayahnya |

**Syarat apa pun pilihannya.**
- Dipegang badan hukum, bukan pribadi.
- Subdomainnya hanya untuk alamat, bukan situs web atau pemasaran, supaya
  perubahan situs tidak menyentuh alamat.
- Perpanjangan domain diatur jangka panjang.
- Ada janji tertulis bahwa akar tidak akan berubah.
- Memakai `https`.

**Bergantung.** A1, B7 (merek dan nama domain sebaiknya sejalan), C3.

**Bahan riset.** Ketersediaan domain yang diinginkan; aturan ICANN untuk
domain umum; layanan w3id.org dan purl.org; cara DOI dan ORCID menjamin
identitas permanen.

**Catatan awal.** Domain milik ekosistem dengan subdomain khusus alamat, dengan
syarat-syarat di atas. Akhiran umum lebih aman untuk ekosistem yang tidak
berpusat di satu negara.

### C2. Aturan pendaftaran nama pemilik

**Pertanyaan.** Siapa yang boleh mendaftarkan nama pemilik seperti `rudi` atau
`klinik-sehat`, dan bagaimana sengketa nama diselesaikan?

**Kenapa penting.**
- Nama pemilik ada di setiap alamat dan tidak pernah berubah.
- Tanpa aturan, nama terkenal bisa didahului pihak lain (penyerobotan nama).

**Hal yang perlu diputuskan.**
1. Siapa yang boleh mendaftar: siapa pun, atau hanya yang terverifikasi.
2. Sengketa: bila nama sama dengan merek terdaftar milik pihak lain.
3. Nama yang dicadangkan selain `standar`, `uniti`, dan `contoh`, misalnya
   nama lembaga negara atau kata yang menyinggung.
4. Pemindahan nama, misalnya ketika perusahaan diakuisisi.
5. Nama yang ditinggalkan: tidak pernah diberikan ke pihak lain, karena
   alamatnya permanen.
6. Apakah nama boleh diperjualbelikan.

**Bergantung.** A1, A2, E3. Bagian bentuknya kelak masuk standar.

**Bahan riset.** Aturan sengketa nama domain (UDRP di ICANN, yang
penyelesaiannya bisa lewat WIPO); aturan sengketa nama paket di npm dan PyPI;
cara GS1 membagikan awalan kode perusahaan lewat organisasi anggotanya di
setiap negara.

**Catatan awal.** Siapa pun boleh mendaftar; pemilik merek terdaftar boleh
meminta nama yang sama dengan bukti; nama tidak diperjualbelikan; nama yang
pernah dipakai tidak pernah diberikan ke pihak lain.

### C3. Modul pribadi: akar yang sama atau sendiri

**Pertanyaan.** Modul yang tidak diterbitkan, misalnya modul internal sebuah
perusahaan, memakai akar ekosistem atau akar milik organisasi itu?
(Pertanyaan terbuka di [`02-alamat`](../bentuk/02-alamat.md) §8.)

**Kenapa penting.**
- Bila memakai akar sendiri, modul pribadi tidak bisa diterbitkan kelak tanpa
  mengganti semua alamatnya.
- Bila memakai akar ekosistem, organisasi perlu mendaftarkan nama pemilik
  walau tidak menerbitkan apa pun.

**Bergantung.** C1, C2.

**Catatan awal.** Akar yang sama: nama pemilik tetap didaftarkan, hanya isinya
yang tidak diterbitkan.

### C4. Catatan milik ekosistem

**Pertanyaan.** Siapa yang menjalankan catatan pusat ekosistem: daftar nama
pemilik, versi modul yang diterbitkan, serta penanda usang dan ditarik
([`07-perubahan`](../bentuk/07-perubahan.md) §8)?

**Kenapa penting.**
- Penanda "ditarik" hanya berguna bila semua pihak membacanya dari tempat yang
  sama.
- Bila catatan pusat tidak bisa diakses, organisasi tetap harus bisa bekerja.
  Karena versi yang dipakai selalu persis (UBAH-14), ini mungkin, tetapi perlu
  dijamin.

**Hal yang perlu diputuskan.** Siapa yang menjalankan; janji ketersediaan;
cadangan dan salinan (*mirror*); apakah organisasi boleh menjalankan salinan
sendiri.

**Bergantung.** A1, C1, B4.

**Bahan riset.** Cara kerja registri npm, crates.io, dan Maven Central; salinan
registri di lingkungan perusahaan yang tertutup.

---

## 7. Topik D: data dan hukum

### D1. Kepemilikan dan tanggung jawab atas data organisasi

**Pertanyaan.** Siapa pemilik fakta yang dicatat sebuah organisasi, dan siapa
yang bertanggung jawab secara hukum atasnya?

**Kenapa penting.**
- Perusahaan tidak akan memakai sistem yang membuat datanya bisa diklaim pihak
  lain.
- Hukum pelindungan data di banyak negara membedakan pengendali data (yang
  menentukan tujuan) dan prosesor data (yang mengolah atas nama pengendali).
  Peran setiap pihak di ekosistem perlu jelas.
- Pemakai berada di banyak negara dengan hukum yang berbeda. Yang aman adalah
  merancang untuk aturan yang paling ketat, supaya bentuknya cukup untuk semua.

**Hal yang perlu diputuskan.**
1. Apakah dinyatakan sebagai prinsip standar bahwa fakta selalu milik
   organisasi yang mencatatnya.
2. Peran hukum setiap pihak: organisasi, penyedia layanan yang menjalankan
   implementasi, dan pemegang ekosistem.
3. Apakah pemegang ekosistem pernah menyimpan atau melihat fakta siapa pun.

**Bergantung.** B1, D2.

**Bahan riset.**
- GDPR (Uni Eropa), yang menjadi acuan banyak hukum pelindungan data lain,
  terutama soal pengendali dan prosesor.
- Hukum lain yang mengikuti pola serupa, sebagai pembanding: CCPA/CPRA
  (California), LGPD (Brasil), PDPA (Singapura), PIPL (Tiongkok), UU PDP
  (Indonesia).
- Pedoman Privasi OECD dan Konvensi 108+ Dewan Eropa, sebagai prinsip lintas
  negara.
- ISO/IEC 27701 (pengelolaan informasi privasi) dan ISO/IEC 29100 (kerangka
  privasi).

**Catatan awal.** Fakta selalu milik organisasi yang mencatatnya; pemegang
ekosistem tidak memiliki dan tidak berhak memakai fakta siapa pun. Mungkin
layak menjadi prinsip ke-13 di [`00-prinsip`](../00-prinsip.md).

### D2. Penghitaman dan data pribadi

**Pertanyaan.** Apakah bentuk penghitaman ([`01-fakta`](../bentuk/01-fakta.md)
§2.6) dan tanda data pribadi ([`04-konsep`](../bentuk/04-konsep.md) §2.8)
memenuhi hukum pelindungan data?

**Kenapa penting.** Keduanya masih **[sementara]**. Bila tidak memenuhi hukum,
organisasi yang tunduk pada hukum itu tidak bisa memakai Uniti.

**Pertanyaan untuk ahli hukum.**
1. Apakah membuat nilai tidak bisa dibaca lagi (misalnya dengan memusnahkan
   kunci enkripsinya), sementara fakta bahwa data itu pernah ada tetap
   tercatat, sudah memenuhi hak penghapusan?
2. Bagaimana bila hak penghapusan berbenturan dengan kewajiban menyimpan
   catatan, misalnya catatan pajak dan akuntansi? Lama wajib simpan berbeda di
   setiap negara.
3. Apakah cukup tanda ya/tidak, atau perlu tingkat untuk data yang lebih peka,
   seperti data kesehatan?
4. Apakah identitas acak sebuah hal sendiri termasuk data pribadi?

**Bergantung.** [`keputusan/0009`](../keputusan/0009-penghitaman.md),
[`keputusan/0022`](../keputusan/0022-tanda-data-pribadi.md).

**Bahan riset.** GDPR Pasal 17 (hak penghapusan) dan pengecualiannya; hak
serupa di hukum lain yang disebut di D1; perbandingan kewajiban penyimpanan
catatan pajak dan akuntansi di beberapa negara; teknik *crypto-shredding*.

### D3. Nilai hukum catatan sebagai bukti

**Pertanyaan.** Apakah catatan Uniti, yang tidak pernah diubah dan selalu
membawa asal-usul, bisa dipakai sebagai alat bukti, dan apa syaratnya?

**Kenapa penting.** Ini bisa menjadi nilai jual yang kuat bagi perusahaan,
tetapi juga menuntut syarat tertentu, misalnya soal siapa yang bertanggung
jawab atas aksi yang dilakukan AI (penyetuju, FAKTA-20).

**Bahan riset.**
- Model hukum UNCITRAL (PBB) tentang perdagangan elektronik (1996) dan tanda
  tangan elektronik (2001), yang menjadi dasar hukum transaksi elektronik di
  banyak negara.
- eIDAS (Uni Eropa) untuk tanda tangan dan stempel waktu elektronik.
- ISO 15489 (pengelolaan arsip) dan ISO 14641 (arsip elektronik yang bisa
  dipercaya).

### D4. Data lintas negara

**Pertanyaan.** Bila organisasi, penyedia layanan, dan pemegang ekosistem
berada di negara yang berbeda, aturan apa yang berlaku saat data berpindah
antarnegara?

**Kenapa penting.**
- Banyak negara membatasi pengiriman data pribadi ke luar negeri, dan sebagian
  mewajibkan data tertentu disimpan di dalam negeri.
- Standar tidak boleh memaksa data berpindah. Bentuknya harus bisa dijalankan
  sepenuhnya di satu negara oleh organisasi yang memerlukannya.

**Bergantung.** A1, C4 (catatan ekosistem tidak boleh memuat fakta
organisasi), D1.

**Bahan riset.** Aturan transfer data di GDPR (Bab V, termasuk klausul kontrak
baku); aturan serupa di hukum lain yang disebut di D1; aturan penyimpanan data
di dalam negeri untuk sektor tertentu, misalnya keuangan dan kesehatan.

---

## 8. Topik E: ekonomi dan keberlanjutan

Topik ini tidak mengubah bentuk standar, tetapi memengaruhi pilihan di topik B.

- **E1. Model bisnis.** Dari mana pemegang ekosistem dan implementasi utama
  dibiayai: layanan terkelola, dukungan berbayar, sertifikasi, fitur khusus
  perusahaan (*open core*), atau gabungan. Pilihan ini menentukan lisensi
  perangkat lunak (B5).
- **E2. Modul berbayar.** Apakah pembuat boleh menjual modulnya lewat
  ekosistem, siapa yang menentukan harga, dan bagaimana pembagiannya. Ini
  memengaruhi hak atas modul (B4).
- **E3. Biaya pendaftaran dan sertifikasi.** Apakah mendaftarkan nama pemilik
  dan mendapat sertifikasi berbayar, dan berapa. Biaya yang terlalu tinggi
  menghambat komunitas open source.
- **E4. Pendanaan pemegang ekosistem.** Bila kelak berupa yayasan, dari mana
  dananya: iuran anggota, sponsor, atau hibah.

---

## 9. Bagian yang kelak kemungkinan menjadi bentuk

Apa pun hasil kajian ini, beberapa hal kemungkinan besar akan ditulis sebagai
bentuk di `bentuk/09-kepemilikan.md`, karena tidak bergantung pada pilihan
hukum:

- setiap isi punya tepat satu pemilik, dan hanya pemilik yang menulis di
  bawah alamatnya (sudah ada di P7 dan ALAMAT-6);
- pemindahan kepemilikan dicatat sebagai pernyataan, tidak menghapus riwayat;
- standar sendiri berversi dengan cara yang sama seperti modul;
- penanda usang, ditarik, dan pengecualian hukum dicatat, bukan disunting.

Bagian-bagian ini ditulis setelah topik A1, B4, C2, dan C4 diputuskan.

## 10. Daftar pertanyaan untuk pertemuan

**Untuk diputuskan sendiri (internal).**
1. Siapa pemegang ekosistem sekarang, dan apakah ada rencana yayasan? (A1)
2. Apa model bisnisnya? (E1, menentukan B5)
3. Domain apa yang sudah dipegang atau diincar? (C1)
4. Seberapa besar kendali yang ingin dipegang, dibandingkan kepercayaan pihak
   luar? (A2, A3)

**Untuk ahli hukum.**
Sebaiknya ahli hukum yang terbiasa dengan perkara lintas negara: hukum
korporasi internasional, kekayaan intelektual, dan pelindungan data.

1. Yurisdiksi dan bentuk badan apa yang paling cocok memegang hak cipta, merek,
   dan domain, dan bisa dipindahkan ke yayasan kelak? (A1)
2. Apakah lisensi Creative Commons 4.0 bisa ditegakkan di yurisdiksi yang
   dipilih dan di negara-negara pemakai utama? (B2, B3)
3. Bentuk perjanjian kontributor yang sah bagi penyumbang dari berbagai
   negara. (B6)
4. Ketersediaan merek "Uniti", kelasnya, dan wilayah pendaftarannya lewat
   Sistem Madrid. (B7)
5. Pertanyaan pelindungan data di D2. (D2)
6. Peran pengendali dan prosesor data untuk setiap pihak. (D1)
7. Syarat catatan elektronik sebagai alat bukti. (D3)
8. Aturan data lintas negara yang paling membatasi rancangan. (D4)

**Untuk calon mitra atau pemakai perusahaan.**
1. Syarat apa yang membuat mereka mau menaruh logika bisnisnya di modul Uniti?
   (B4)
2. Lisensi perangkat lunak apa yang bisa diterima bagian hukum mereka? (B5)
3. Apakah sertifikasi berarti bagi mereka? (B7)
