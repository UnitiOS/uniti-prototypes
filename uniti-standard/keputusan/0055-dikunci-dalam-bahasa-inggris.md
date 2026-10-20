# 0055. v0.1 dikunci dalam bahasa Inggris, di direktorinya sendiri

Tanggal: 2026-10-20
Status: diterima

**Latar**
Menurut 0052 butir 3, tahap 8 mengunci, menerjemahkan, dan mengemas v0.1.
‹akar› harus diputuskan, dan `keputusan/`, `kajian/`, dan `uji/` tetap
berbahasa Indonesia. Uji singkat menambahkan satu hal lagi yang harus
diputuskan pemilik: bahasa untuk nama yang dibaca mesin
([`uji/03-uji-singkat.md`](../uji/03-uji-singkat.md) §6.2).

Ada tiga hal yang membuat rencana 0052 perlu ditegaskan:

- **Domain untuk akar belum ada.** Sistem pertama tidak boleh menunggu domain
  itu.
- **Contoh yang bisa dijalankan ditulis dengan notasi.** Bila nama yang dibaca
  mesin menjadi bahasa Inggris, contoh juga berubah, padahal menurut 0052
  `uji/` tetap berbahasa Indonesia.
- **Standar harus berdiri sendiri.** Sistem pertama tidak boleh bergantung
  pada repositori prototipe.

**Keputusan**
1. **Akar sementara.** Sampai domain yang sebenarnya ada, akarnya
   `https://uniti.example`. Alamat disimpan dan ditulis tanpa akar. Akar
   dipasang hanya saat alamat ditulis lengkap. Akar boleh diganti satu kali,
   sebelum v0.1 stabil. Sesudah itu akar tidak boleh berubah
   ([`bentuk/02-alamat.md`](../bentuk/02-alamat.md) §2.5, ALAMAT-13 sampai
   ALAMAT-15).
2. **Nama yang dibaca mesin memakai bahasa Inggris.** Yang termasuk:
   - kata kunci notasi;
   - pilihan bentuk, misalnya arah dan golongan angka;
   - nama pemilik yang dicadangkan dan alamat bagian bentuk;
   - nama modul, konsep, dan sifat di kamus dan pustaka;
   - nama bagian kartu, macam contoh, dan macam alasan.

   Semuanya ditetapkan dalam satu tabel nama yang ditinjau pemilik sebelum
   apa pun diterjemahkan. Katanya dipilih yang sederhana, supaya mudah
   dipahami manusia dan agen. Bila ada istilah yang sudah umum di bidangnya,
   istilah itu yang dipakai.

   Nama yang ditulis pembuat modul tetap bebas, asalkan memakai huruf Latin
   dasar. Label tetap per bahasa, misalnya `label.en` dan `label.id`. Notasi
   berbahasa Indonesia tidak dipertahankan. Notasi dalam bahasa lain dengan
   arti yang sama persis boleh ditambahkan kelak
   ([`lampiran/A-tata-tulis.md`](../lampiran/A-tata-tulis.md) §8 nomor 2).
3. **Satu bahasa, satu teks.** Teks bahasa Inggris menjadi satu-satunya teks
   normatif, dan isi direktori baru seluruhnya berbahasa Inggris.

   | Bagian | Nasibnya |
   |---|---|
   | `00-prinsip`, `01-istilah`, `bentuk/`, `lampiran/`, `isi/` | Diterjemahkan |
   | Contoh yang bisa dijalankan (`uji/acuan/kasus/`) | Diterjemahkan, dan menjadi uji kesesuaian |
   | `keputusan/` | Diterjemahkan |
   | Penghitung acuan, termasuk nama di kodenya | Diterjemahkan |
   | Laporan di `uji/` dan `uji/periksa/` | Tetap di arsip |
   | `kajian/` | Tetap di arsip. Diterjemahkan saat v0.2 dimulai |
   | `PERUBAHAN.md` | Tetap di arsip. Diganti catatan perubahan baru yang dimulai dari v0.1 |
4. **Terjemahan tidak memperbaiki.** Artinya harus sama persis, dan tidak
   ada informasi yang hilang. Setiap dokumen diperiksa dengan dua cara:
   - **Pemeriksaan mekanis.** Nomor aturan, bagian, tabel dan barisnya,
     contoh, dan blok kode harus sama. Semua tautan harus hidup.
   - **Pembacaan pembanding.** Dilakukan oleh agen yang bukan penerjemahnya,
     dan hanya mencari arti yang berubah atau hilang.

   Semua contoh dijalankan ulang, dan hasilnya harus sama persis. Temuan
   disaring dengan H1 sampai H4 (0052). Yang bukan penghalang masuk daftar
   sesudah v0.1.
5. **Direktori sendiri.** Standar berbahasa Inggris dibuat di repositori git
   sendiri, sejajar dengan prototipe, dan tidak menautkan apa pun di luar
   dirinya. Repositori itu dimulai bersih. Riwayat lama tetap ada di
   repositori prototipe, dan folder ini dibekukan sebagai arsip.
6. **Kemasan memuat bagian teknis**, karena standar ini akan menjadi acuan
   implementasi:
   - **Panduan implementasi.** Model data dan langkah-langkah dalam bentuk
     pseudocode untuk aturan yang sudah ada: membaca fakta, memeriksa aksi,
     dan menghitung. Panduan ini hanya menjelaskan. Bila berbeda, teks
     normatif yang benar.
   - **Uji kesesuaian.** Dikelompokkan per tingkat (`08` §2.9), dengan
     masukan, hasil yang diharapkan, dan arti lulus yang jelas.
   - **Penghitung acuan** sebagai contoh implementasi yang bisa dijalankan.
     Ia tetap bukan bagian dari standar.
   - Format pertukaran mesin (lampiran A §8 nomor 3) tetap ditunda, karena
     itu kemampuan baru.

**Alternatif**
- *Menunggu domain sebelum dikunci.* Ditolak: sistem pertama tertunda tanpa
  batas. Karena alamat ditulis tanpa akar, mengganti akar kelak murah.
- *Memakai layanan alamat permanen yang sudah ada, misalnya w3id.org, sebagai
  akar sementara.* Ditolak untuk sekarang: perlu pendaftaran ke pihak luar,
  dan bila akhirnya dipakai domain sendiri, akarnya tetap harus diganti.
- *Nama yang dibaca mesin tetap berbahasa Indonesia, dan hanya teksnya yang
  diterjemahkan.* Ditolak: standar ini untuk ekosistem lintas negara, dan nama
  itu menjadi permanen begitu ada fakta yang mencatatnya.
- *Teks Indonesia dan Inggris dirawat berdampingan.* Ditolak: dua teks
  normatif berarti dua cara membaca (H1).
- *Laporan uji dan kajian ikut diterjemahkan.* Ditolak untuk sekarang:
  isinya riwayat dan bahan diskusi, bukan aturan. Bukti yang hidup ada di uji
  kesesuaian.
- *Riwayat git lama dibawa ke repositori baru.* Ditolak: riwayatnya
  berbahasa Indonesia, dan tetap tersedia di repositori prototipe.

**Akibat**
- 0052 butir 3 sebagian diganti. `keputusan/` ikut diterjemahkan, contoh
  pindah ke uji kesesuaian, sedangkan laporan `uji/` dan `kajian/` tetap di
  arsip.
- 0010: akarnya kini ada, walaupun sementara.
- `bentuk/02-alamat.md`: §2.2, §2.5, ALAMAT-13 sampai ALAMAT-15, §6, dan §8.
  `01-istilah`: Akar. `README.md`: tanda [sementara], status **dikunci**, dan
  bahasa.
- Perapian R1, R2, R4, dan R5 ([`uji/03-uji-singkat.md`](../uji/03-uji-singkat.md)
  §6.3) dikerjakan bersama keputusan ini, sebelum diterjemahkan:
  - **R1.** Rujukan ke `09-kepemilikan` menjadi v0.2.
  - **R2.** Modul `uniti/*` menjadi v1.
  - **R4.** Contoh lampiran A §4 memakai `barang` dari kamus.
  - **R5.** 00 §7 mengikuti 0052.
- Urutan tahap 8:
  1. keputusan ini dan perapian;
  2. tabel nama dan pedoman terjemahan, ditinjau pemilik;
  3. nama di notasi, contoh, dan penghitung acuan diganti, dan semua uji
     harus memberi hasil yang sama;
  4. terjemahan;
  5. pemeriksaan mekanis dan pembacaan pembanding;
  6. kemasan;
  7. dikunci.
