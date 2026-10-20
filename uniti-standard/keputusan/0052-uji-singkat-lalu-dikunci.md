# 0052. Tahap 7 menjadi uji singkat, lalu v0.1 dikunci, dan sistem pertama dibangun baru

Tanggal: 2026-10-20
Status: diterima

**Latar**
Menurut 0004, tahap 7 membekukan v0.1, lalu membandingkannya dengan sistem.
Menurut 0048 butir 4, uji skala dan implementasi kedua juga dikerjakan di
tahap 7. Ada tiga masalah:

- **Prototipe dibangun dengan model lain.** Setiap perbedaan dengan prototipe
  memancing pertanyaan "mana yang benar", dan jawabannya tidak membuktikan
  apa pun tentang standar.
- **Uji yang besar sama dengan membangun sistem kedua** hanya untuk menguji
  standar. Uji skala juga butuh implementasi yang cepat, dan penghitung acuan
  sengaja lambat.
- **Uji yang besar selalu menghasilkan banyak temuan.** Tanpa batas yang
  tegas, tahap ini tidak pernah selesai dan berubah menjadi penyempurnaan
  kecil yang tidak ada habisnya.

Sesudah v0.1, pemilik akan langsung membangun **sistem baru** dari standar.
Prototipe tidak diubah. Komponennya yang sudah bekerja diambil, tetapi harus
mengikuti standar. Sistem itulah implementasi kedua yang sebenarnya.

**Keputusan**
1. **Tahap 7 adalah uji singkat**, terutama di atas kertas. Tujuannya
   memastikan bahwa standar masuk akal, dan secara logika lebih baik dari
   prototipe. Ada tiga pertanyaan, dan hasilnya ditulis di
   [`uji/03-uji-singkat.md`](../uji/03-uji-singkat.md):
   - **7.1** Apakah standar menyelesaikan masalah yang ditemukan di
     prototipe? Daftarnya tertutup, ditambah satu kasus tukar modul yang
     dijalankan penghitung acuan.
   - **7.2** Apakah ada yang hilang? Yang sudah bekerja baik di prototipe dan
     termasuk cakupan standar harus punya tempat di standar.
   - **7.3** Apakah standar masuk akal sebagai satu kesatuan? Yang dicari
     adalah pertentangan antardokumen, ukurannya, dan jangkauan perubahan.
     Ditambah satu pembacaan pembanding oleh agen terpisah yang hanya membaca
     standar.
2. **Aturan main tahap 7 dan 8.** Hanya **penghalang** yang diperbaiki.
   Temuan disebut penghalang hanya bila memenuhi salah satu dari empat syarat:
   - **H1.** Teks bisa dibaca dua cara, sehingga dua implementasi bisa
     berbeda hasilnya.
   - **H2.** Kasus nyata tidak bisa ditulis dengan bentuk. Kekurangan isi
     tidak termasuk.
   - **H3.** Bentuk memaksa hitung ulang seluruhnya dalam keadaan biasa.
   - **H4.** Dua dokumen standar saling bertentangan.

   Temuan lain ditulis satu baris di daftar `sesudah-v0.1`, tanpa dianalisis.
   Setiap penghalang paling banyak dua putaran perbaikan; sesudah itu pemilik
   memutuskan. **Rem darurat:** bila ada lebih dari lima penghalang, atau
   satu penghalang di fakta, alamat, atau perubahan, uji dihentikan dan
   dasarnya dievaluasi, bukan ditambal. Setiap langkah diakhiri laporan
   singkat kepada pemilik.
3. **Tahap 8: dikunci, diterjemahkan, dikemas.**
   - ‹akar› diputuskan.
   - Dokumen normatif diterjemahkan ke bahasa Inggris: `00-prinsip`,
     `01-istilah`, `bentuk/`, `lampiran/`, dan `isi/`. `keputusan/`,
     `kajian/`, dan `uji/` tetap berbahasa Indonesia.
   - Kemasannya: penjelasan untuk orang, satu berkas masuk untuk agen, dan uji
     kesesuaian dari contoh yang sudah ada.
4. **Dikunci tidak sama dengan stabil.**
   - **Dikunci:** v0.1 berstatus usulan, dan tidak ada lagi penambahan.
     Perubahan hanya boleh untuk penghalang yang ditemukan saat membangun
     sistem pertama, masing-masing dengan keputusan sendiri.
   - **Stabil:** v0.1 menjadi stabil setelah sistem pertama lulus uji
     kesesuaian tingkat 1 (`08` §2.9), atau sebelum ekosistem dibuka untuk
     pihak luar, mana yang lebih dulu.
5. **Sistem pertama dibangun baru dari standar.** Prototipe tidak diubah.
   Komponennya yang sudah bekerja boleh diambil, dengan syarat mengikuti
   standar. Uji skala dan implementasi kedua dikerjakan di sistem itu, dan
   ukurannya adalah uji kesesuaian. Teknologi dan rincian sistem itu
   diputuskan nanti, di luar standar.

**Alternatif**
- *Implementasi kedua ditulis buta oleh agen, ditambah tiga aturan publik
  dan uji skala, sebelum dibekukan.* Ditolak: sama dengan membangun sistem
  kedua hanya untuk menguji, padahal sistem baru akan melakukannya.
- *Membandingkan dengan prototipe yang berjalan.* Ditolak: model keduanya
  berbeda, dan perbandingannya menarik perhatian ke hal lain.
- *Langsung stabil saat dikunci.* Ditolak: kesalahan bentuk yang ditemukan
  sistem pertama hanya bisa ditambal dengan menambah, tidak bisa diperbaiki.
- *Mengubah prototipe supaya mengikuti standar.* Ditolak: setiap perubahan
  menawar dengan bentuk lama prototipe.

**Akibat**
- 0001 sebagian diganti. Hasil perbandingan dengan sistem bukan lagi daftar
  perubahan untuk prototipe, tetapi sistem baru yang dibangun dari standar.
- 0004 sebagian diganti. Tahap 7 menjadi uji singkat, dan tahap 8 (dikunci,
  diterjemahkan, dikemas) ditambahkan.
- 0048 butir 4 diganti. Uji skala dan implementasi kedua pindah ke sistem
  pertama.
- `uji/01-hitung.md` §7 dan `uji/README.md` mengikuti keputusan ini.
- `README.md`: arti status "dikunci" ditulis di tahap 8, saat v0.1 dikunci.
