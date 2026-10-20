# Fakta

Status: draf

## 1. Tujuan

Fakta adalah satu-satunya hal yang benar-benar disimpan sebuah organisasi.
Segala angka, laporan, dan tampilan diturunkan darinya. Bentuk fakta
menentukan agar setiap fakta bisa dipercaya, ditelusuri asalnya, dibaca
kembali seperti keadaannya pada hari mana pun, dan tidak pernah hilang, apa pun
yang berubah di sekitarnya.

## 2. Definisi

### 2.1 Bagian-bagian sebuah fakta

Sebuah fakta adalah **satu pernyataan tentang satu hal**. Ia terdiri dari:

| Bagian | Artinya | Contoh |
|---|---|---|
| **Identitas** | Kode unik fakta itu sendiri | `f-8c21…` |
| **Subjek** | Hal yang dibicarakan | sewa R1 |
| **Sifat** | Apa yang dikatakan tentang subjek, ditunjuk dengan alamatnya | pelanggan |
| **Nilai** | Isinya: teks, angka, tanggal, atau hal lain yang dirujuk | Budi |
| **Waktu berlaku** | Sejak kapan fakta itu benar di dunia | 6 Oktober 2026 |
| **Ragam** | Apa yang dilakukan fakta ini terhadap fakta lain (§2.3) | pernyataan |
| **Sasaran** | Fakta lama yang disentuhnya, bila ragamnya bukan pernyataan | — |
| **Versi acuan** | Versi modul yang dipakai saat fakta ini dinyatakan | penyewaan v2 |
| **Aksi** | Aksi yang mencatatnya, beserta asal-usulnya (§2.4) | aksi "catat sewa" |

Bentuk nilai dan arti waktu dirinci di [`03-nilai.md`](03-nilai.md). Bentuk
alamat sifat dirinci di [`02-alamat.md`](02-alamat.md).

### 2.2 Hal

**Hal** adalah apa pun yang bisa dibicarakan: orang, barang, kejadian, janji,
dokumen. Setiap hal punya **identitas**:

- acak, unik di seluruh dunia, dan permanen;
- tidak mengandung makna apa pun;
- tidak pernah dipakai ulang untuk hal lain.

Kode yang bermakna bagi manusia, seperti nomor pelanggan, kode barang, atau
nomor induk, adalah **sifat** dari hal itu, bukan identitasnya.

Konsep tempat sebuah hal tergolong (misalnya "Sewa" atau "Orang") dinyatakan
dengan satu sifat dasar milik bentuk, yaitu **jenis**. Jenis adalah fakta
seperti fakta lainnya. Jenis adalah apa hal itu sebenarnya; peran seperti
pelanggan atau pasien bukan jenis (lihat [`04-konsep.md`](04-konsep.md) §2.5).

### 2.3 Ragam fakta

Setiap fakta adalah salah satu dari enam ragam. Lima ragam pertama diturunkan
dari dua pertanyaan tentang fakta lama yang disentuh: *apakah dulu benar?* dan
*apakah ada nilai penggantinya?*

| | Ada nilai pengganti | Tidak ada nilai pengganti |
|---|---|---|
| **Dulu benar** (dunia berubah) | **Penggantian** | **Pengakhiran** |
| **Tidak pernah benar** (pencatatannya salah) | **Koreksi** | **Penarikan** |

| Ragam | Artinya | Punya nilai? | Punya sasaran? |
|---|---|---|---|
| **Pernyataan** | Fakta yang tidak menyentuh fakta lain | ya | tidak |
| **Penggantian** | Sasaran dulu benar; sejak waktu berlaku fakta ini, nilainya diganti | ya | ya |
| **Pengakhiran** | Sasaran dulu benar; sejak waktu berlaku fakta ini, ia tidak berlaku lagi | tidak | ya |
| **Koreksi** | Sasaran tidak pernah benar; fakta ini menggantikannya sepenuhnya | ya | ya |
| **Penarikan** | Sasaran tidak pernah benar; tidak ada penggantinya | tidak | ya |
| **Penghitaman** **[sementara]** | Sasaran tetap berlaku, tetapi nilainya tidak boleh dibaca lagi (§2.6) | tidak | ya |

Ragam adalah bentuk, dan daftarnya tertutup. **Alasan** sebuah perubahan
(salah ketik, keputusan pengadilan, laporan pelanggan, hasil audit) adalah isi,
dan daftarnya terbuka.

### 2.4 Aksi dan asal-usul

Fakta tidak pernah dicatat sendirian. Setiap fakta dicatat oleh tepat satu
**aksi**, dan satu aksi boleh mencatat banyak fakta sekaligus. Aksilah yang
membawa asal-usul:

| Bagian aksi | Artinya | Wajib? |
|---|---|---|
| **Pelaku** | Siapa yang menyatakan. Pelaku adalah sebuah hal; apakah ia orang, AI, atau mesin adalah fakta tentang pelaku itu | wajib |
| **Penyetuju** | Siapa yang menyetujui dan bertanggung jawab, bila berbeda dari pelaku | wajib bila pelaku tidak bertanggung jawab sendiri |
| **Waktu dicatat** | Kapan aksi ini dicatat | wajib |
| **Sumber** | Dari mana fakta-faktanya datang: diketik, diimpor, dari alat, dari sistem lain, … | wajib |
| **Nama aksi** | Apa yang dilakukan, dalam kata-kata manusia | sebaiknya |
| **Alasan** | Kenapa, untuk aksi yang mengoreksi, menarik, atau menghitamkan | wajib untuk ragam tersebut |
| **Tingkat keyakinan**, **dasar wewenang** | Seberapa yakin, dan atas dasar apa pelaku berwenang | boleh |

Bagiannya adalah bentuk. Pilihan isinya (jenis sumber, daftar alasan, tingkat
keyakinan) adalah isi, dan dirinci di kamus.

### 2.5 Membaca fakta pada dua waktu

Setiap pertanyaan tentang sebuah hal diajukan pada **dua waktu**:

- **waktu berlaku** *T*: keadaan dunia pada tanggal berapa yang ditanyakan;
- **diketahui per** *D*: menurut apa yang sudah dicatat sampai tanggal berapa.

Nilai sifat *P* dari subjek *S* pada (*T*, *D*) dibaca begini:

1. Ambil semua fakta tentang *S* dan *P* yang waktu dicatatnya paling lambat *D*.
2. Buang setiap fakta yang dikoreksi atau ditarik oleh fakta lain di langkah 1.
3. Dari yang tersisa, ambil fakta yang waktu berlakunya paling lambat *T*.
   - **Sifat yang satu nilainya** dibaca sebagai satu garis waktu. Yang
     berlaku adalah fakta bernilai atau pengakhiran yang waktu berlakunya
     paling akhir; bila waktu berlakunya sama, yang dicatat paling akhir.
     Bila yang terakhir itu pengakhiran, sifat itu tidak punya nilai pada
     *T*.
   - **Sifat yang banyak nilainya** dibaca per nilai. Sebuah fakta bernilai
     berlaku bila belum diganti atau diakhiri oleh fakta lain di langkah ini.
   - **Koreksi mengambil tempat sasarannya sepenuhnya.** Penggantian atau
     pengakhiran atas sasaran itu juga mengganti atau mengakhiri koreksinya.
     Koreksi atas sebuah penggantian juga mengganti sasaran penggantian itu.
4. Fakta yang dihitamkan tetap dihitung berlaku, tetapi nilainya dibaca sebagai
   "dihitamkan".

Waktu berlaku sebuah penarikan atau penghitaman tidak dibaca, karena
sasarannya dibuang atau dihitamkan pada setiap waktu. Penulisnya SEBAIKNYA
memakai waktu berlaku sasarannya.

Contoh langkah 3, untuk tarif yang satu nilainya
([`keputusan/0044`](../keputusan/0044-pelengkap-dari-penghitung-acuan.md),
[`keputusan/0053`](../keputusan/0053-membaca-fakta-yang-dibetulkan.md)):

- Tarif 100 sejak 1 Oktober, diganti 150 sejak 1 November, lalu tarif
  1 Oktober dikoreksi menjadi 120. Tarif Oktober 120, dan tarif November 150.
- Tarif 150 sejak Januari, diganti 175 sejak November. Ternyata salah ketik,
  dan 175 dikoreksi menjadi 180. Tarif Desember 180.
- Tarif 100 sejak Januari, diganti 150 sejak November. Belakangan diketahui
  bahwa tarif sudah 120 sejak Juni, dan itu dicatat sebagai penggantian atas
  tarif Januari. Tarif Juli 120, dan tarif Desember 150.

Dalam ketiganya, tidak pernah ada dua tarif sekaligus.

Karena aturannya tetap, dua pembaca yang mengajukan pertanyaan yang sama selalu
mendapat jawaban yang sama, dan apa yang diketahui pada hari mana pun selalu
bisa dibaca kembali.

### 2.6 Penghitaman **[sementara]**

> Bagian ini menyangkut hak hukum pihak luar, misalnya hak seseorang untuk
> meminta data pribadinya dihapus. Bentuknya ditulis sekarang, tetapi masih
> bisa berubah setelah dibahas dengan pihak yang paham hukumnya.

Penghitaman membuat nilai sebuah fakta tidak bisa dibaca lagi, tanpa
menghapus faktanya. Yang tetap terlihat: bahwa fakta itu pernah ada, tentang
apa, kapan, oleh siapa, dan bahwa ia dihitamkan, kapan, dan atas alasan apa.
Cara teknis menghitamkan (mengosongkan nilai, atau mengunci nilai lalu
memusnahkan kuncinya) diserahkan ke implementasi.

### 2.7 Hasil hitungan bukan fakta

Angka yang diturunkan dari fakta, seperti jumlah, saldo, atau rata-rata, bukan
fakta. Ia boleh disimpan untuk mempercepat pembacaan, tetapi tidak pernah
menjadi sumber kebenaran. Bentuknya dirinci di
[`06-aturan-hitung.md`](06-aturan-hitung.md).

## 3. Aturan

**Fakta**

- **FAKTA-1.** Sebuah fakta WAJIB memiliki identitas, subjek, sifat, waktu
  berlaku, ragam, versi acuan, dan aksi.
- **FAKTA-2.** Sebuah fakta WAJIB menyatakan tepat satu nilai bila ragamnya
  pernyataan, penggantian, atau koreksi, dan TIDAK BOLEH menyatakan nilai bila
  ragamnya pengakhiran, penarikan, atau penghitaman.
- **FAKTA-3.** Fakta yang sudah dicatat TIDAK BOLEH diubah atau dihapus. Setiap
  perubahan WAJIB berupa fakta baru.
- **FAKTA-4.** Hasil hitungan TIDAK BOLEH dicatat sebagai fakta.

**Hal**

- **FAKTA-5.** Identitas sebuah hal WAJIB unik di seluruh dunia, permanen, dan
  tidak bermakna. Identitas TIDAK BOLEH dipakai ulang.
- **FAKTA-6.** Kode yang bermakna bagi manusia WAJIB dicatat sebagai sifat,
  bukan sebagai identitas.
- **FAKTA-7.** Setiap hal WAJIB memiliki fakta jenis yang menyatakan konsep
  tempat ia tergolong.

**Ragam dan sasaran**

- **FAKTA-8.** Ragam WAJIB salah satu dari: pernyataan, penggantian,
  pengakhiran, koreksi, penarikan, penghitaman.
- **FAKTA-9.** Fakta yang ragamnya bukan pernyataan WAJIB menyebut tepat satu
  sasaran, yaitu fakta yang sudah tercatat sebelumnya, dengan subjek dan sifat
  yang sama.
- **FAKTA-10.** Waktu berlaku sebuah penggantian atau pengakhiran WAJIB lebih
  lambat daripada waktu berlaku sasarannya. Bila waktu berlaku sasarannya yang
  salah, yang dipakai adalah koreksi.
- **FAKTA-11.** Koreksi WAJIB menyasar fakta yang punya nilai. Pengakhiran yang
  salah diperbaiki dengan menariknya lalu mencatat pengakhiran yang benar.
- **FAKTA-12.** Bila subjek atau sifat sebuah fakta yang salah, fakta itu WAJIB
  ditarik dan fakta yang benar dicatat sebagai pernyataan baru. Koreksi TIDAK
  BOLEH mengganti subjek atau sifat.
- **FAKTA-13.** Penarikan TIDAK BOLEH menyasar penarikan lain. Fakta yang
  ternyata benar dinyatakan kembali sebagai pernyataan baru.
- **FAKTA-14.** Untuk sifat yang hanya memegang satu nilai pada satu waktu,
  nilai baru WAJIB berupa penggantian yang menyasar nilai yang berlaku pada
  waktu berlaku penggantian itu, atau koreksi atas fakta yang salah, bukan
  pernyataan kedua. Sebuah aksi TIDAK BOLEH mencatat dua nilai untuk sifat
  seperti itu pada hal dan waktu berlaku yang sama.

**Waktu**

- **FAKTA-15.** Waktu dicatat WAJIB diberikan oleh pencatat pada saat aksi
  dicatat, dan TIDAK BOLEH diisi oleh pelaku.
- **FAKTA-16.** Waktu berlaku BOLEH di masa lalu maupun di masa depan.
- **FAKTA-17.** Pembacaan pada dua waktu WAJIB mengikuti langkah di §2.5.

**Aksi dan asal-usul**

- **FAKTA-18.** Setiap fakta WAJIB dicatat oleh tepat satu aksi, dan semua fakta
  dalam satu aksi WAJIB tercatat bersama-sama atau tidak sama sekali.
- **FAKTA-19.** Setiap aksi WAJIB memiliki pelaku, waktu dicatat, dan sumber.
- **FAKTA-20.** Bila pelaku tidak bertanggung jawab sendiri atas aksinya,
  misalnya AI atau mesin yang bertindak untuk orang lain, aksi WAJIB menyebut
  penyetuju.
- **FAKTA-21.** Aksi yang mengoreksi, menarik, atau menghitamkan WAJIB
  menyebut alasan.
- **FAKTA-22.** Aksi SEBAIKNYA memiliki nama aksi dalam kata-kata manusia.

**Penghitaman [sementara]**

- **FAKTA-23.** Penghitaman WAJIB menyasar fakta yang sifatnya ditandai sebagai
  data pribadi. Sifat yang tidak ditandai TIDAK BOLEH dihitamkan.
- **FAKTA-24.** Penghitaman TIDAK BOLEH ditarik atau dikoreksi.
- **FAKTA-25.** Setelah penghitaman, nilai sasarannya TIDAK BOLEH bisa dibaca
  oleh siapa pun, sedangkan bagian lain dari fakta itu WAJIB tetap terbaca.

## 4. Contoh

**Penyewaan alat.** Budi menyewa tenda pada 6 Oktober. Kasir salah mengetik
nama pelanggannya, lalu memperbaikinya keesokan harinya.

| Fakta | Subjek | Sifat | Nilai | Berlaku | Ragam | Sasaran | Dicatat |
|---|---|---|---|---|---|---|---|
| f1 | sewa R1 | jenis | Sewa | 6 Okt | pernyataan | — | 6 Okt 10:02 |
| f2 | sewa R1 | pelanggan | Bodi | 6 Okt | pernyataan | — | 6 Okt 10:02 |
| f3 | sewa R1 | pelanggan | Budi | 6 Okt | koreksi | f2 | 7 Okt 08:15 |

- Dibaca per 6 Oktober pukul 12.00: pelanggannya Bodi, karena itulah yang
  diketahui saat itu.
- Dibaca per 7 Oktober pukul 12.00 atau sesudahnya: pelanggannya Budi, dan
  sejak 6 Oktober.
- f1 dan f2 dicatat oleh satu aksi ("catat sewa", pelaku: kasir Sari, sumber:
  diketik). f3 dicatat oleh aksi lain dengan alasan "salah ketik".

**Klinik.** Harga konsultasi naik mulai 1 November. Lalu seorang pasien
berhenti menjadi pasien langganan.

| Fakta | Subjek | Sifat | Nilai | Berlaku | Ragam | Sasaran |
|---|---|---|---|---|---|---|
| f10 | konsultasi umum | harga | Rp150.000 | 1 Jan | pernyataan | — |
| f11 | konsultasi umum | harga | Rp175.000 | 1 Nov | penggantian | f10 |
| f20 | pasien Ani | langganan | ya | 1 Mar | pernyataan | — |
| f21 | pasien Ani | langganan | — | 1 Okt | pengakhiran | f20 |

- Harga pada 15 Oktober tetap Rp150.000. f10 tidak salah; dunia yang berubah.
- Pada 15 Oktober, Ani tidak lagi pasien langganan. Pada 15 September ia masih
  pasien langganan.

**Sekolah, dengan pelaku AI.** Asisten AI mengusulkan nilai ujian dari lembar
yang dipindai, lalu guru menyetujuinya. Aksinya: pelaku "asisten AI", penyetuju
"Bu Rina", sumber "pindaian".

## 5. Bukan contoh

- **"Saldo kas hari ini Rp2.400.000"** adalah hasil hitungan, bukan fakta.
- **Satu fakta yang menyatakan dua nilai** ("telepon: 0812… dan 0813…"). Itu
  dua fakta.
- **Mengubah nilai fakta lama di tempatnya.** Setiap perubahan adalah fakta
  baru.
- **Nomor pelanggan "PLG-001" sebagai identitas.** Itu sifat.
- **Fakta tanpa aksi**, misalnya data yang muncul tanpa diketahui siapa yang
  mencatatnya.

## 6. Alasan

- **Fakta tidak punya waktu selesai.** Sebuah fakta berakhir ketika ada fakta
  lain yang mengganti atau mengakhirinya. Karena itu tidak ada fakta lama yang
  perlu disunting ketika sesuatu berakhir, dan setiap fakta terhubung dengan
  fakta yang mengikutinya. ([`keputusan/0005`](../keputusan/0005-fakta-tanpa-waktu-selesai.md))
- **Ragamnya diturunkan dari dua pertanyaan**, bukan dari contoh, sehingga
  lengkap dengan sendirinya. ([`keputusan/0006`](../keputusan/0006-ragam-fakta.md))
- **Sifat yang satu nilainya dibaca sebagai garis waktu.** Sasaran sebuah
  penggantian bisa usang ketika riwayatnya dibetulkan, sedangkan waktu
  berlaku tidak. Dengan membaca menurut waktu berlaku, koreksi dan perubahan
  yang baru diketahui belakangan tidak pernah menghasilkan dua nilai
  sekaligus. ([`keputusan/0053`](../keputusan/0053-membaca-fakta-yang-dibetulkan.md))
- **Asal-usul: bagiannya bentuk, pilihannya isi.** Setiap fakta selalu menjawab
  siapa, lewat apa, dari mana, dan kapan, sementara jenis sumber dan alasan
  bisa terus bertambah. ([`keputusan/0007`](../keputusan/0007-asal-usul.md))
- **Hasil hitungan bukan fakta**, supaya tidak pernah ada dua kebenaran yang
  bisa saling bertentangan. ([`keputusan/0008`](../keputusan/0008-hasil-hitungan.md))
- **Penghitaman** adalah titik tengah antara "fakta tidak pernah hilang" dan
  hak hukum atas data pribadi. ([`keputusan/0009`](../keputusan/0009-penghitaman.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Subjek, sifat, nilai | RDF (W3C): *subject, predicate, object* |
| Waktu berlaku dan waktu dicatat | *valid time* dan *transaction time*; tabel bitemporal di SQL (ISO/IEC 9075:2011) |
| Aksi, pelaku, sumber | PROV-O (W3C): *Activity*, *Agent*, *wasAttributedTo*, *hadPrimarySource* |
| Koreksi dan penarikan tanpa menghapus | pembukuan berpasangan: kesalahan diperbaiki dengan jurnal pembalik, bukan dengan menghapus |

## 8. Pertanyaan terbuka

1. **Penghitaman** (§2.6): bentuknya perlu ditinjau bersama pihak yang paham
   hukum perlindungan data.
2. **Satu hal di dua organisasi.** Bila Budi tercatat di dua organisasi, ia
   punya dua identitas. Bentuk fakta "sama dengan" antarorganisasi, dan siapa
   yang boleh menyatakannya, belum ditentukan.
3. **Fakta tentang fakta.** Selain asal-usul, apakah perlu bentuk untuk
   menyatakan sesuatu tentang fakta lain, misalnya "fakta ini dipersengketakan"?
