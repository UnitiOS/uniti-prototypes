# Perubahan

Riwayat versi Standar Uniti. Versi terbaru di atas.

## v0.1 (sedang ditulis)

**Penghitung acuan, langkah 2 (2026-10-19):** bukan bagian standar.
- `uji/acuan/`: nilai dan operasi dalam Python tanpa pustaka tambahan, dengan
  79 uji kecil per aturan HITUNG, termasuk lima titik batas dari laporan
  pemeriksaan angka. 14 temuan tentang hal yang belum diatur standar.

**Tata tulis (2026-10-19):** langkah 1 penghitung acuan.
- `lampiran/A-tata-tulis.md`: notasi acuan untuk aturan, contoh, dan kartu;
  nilai tetap, satuan [sementara], nama dan alamat, urutan baca, bentuk
  panggilan setiap operasi, bentuk lengkap dan ringkas, satu fakta per baris
  di contoh. Aturan TULIS-1 s.d. 21. Daftar satuan sementara memuat
  1 tahun = 12 bulan.
- `keputusan/0042`, `0043`.
- `bentuk/06-aturan-hitung.md`: hasil `bagi_habis`, bagian rentang, sama
  dengan untuk rekaman dan kumpulan, operasi `sumbangan`, satuan sebagai
  pilihan. Aturan HITUNG-49.
- `bentuk/08-bukti.md`: zona waktu baku contoh, fakta awal tidak diperiksa.
  Aturan BUKTI-29 dan 30.
- `bentuk/03-nilai.md`: satuan adalah pilihan dari daftar kode.
- `bentuk/06-aturan-hitung.md`, `bentuk/08-bukti.md`: rujukan ke lampiran A;
  contoh di `08` §4 ditulis ulang dengan tahun dan zona waktu.
- `README.md`, `01-istilah.md`: lampiran di peta isi; istilah notasi acuan,
  pengikat, nama antara, kata kunci, bentuk lengkap dan ringkas.

**Pemeriksaan angka (2026-10-19):** bukan bagian standar.
- `uji/periksa/01-hitung.md`: 34 kasus uji kertas dihitung ulang oleh agen AI
  terpisah, tanpa melihat aturan dan jawaban. Satu angka salah (P1, tanpa
  modul sewa: 7, bukan 8).
- `uji/01-hitung.md`: angka P1 diperbaiki; kebijakan yang tersirat di K4, K6,
  dan J3 ditulis jelas.

**Tahap 4, bagian 2 (2026-10-19):** aturan hitung dan bukti.
- `bentuk/06-aturan-hitung.md`: tiga golongan angka, sifat hitungan, bantu,
  syarat, dan sumbangan; daftar operasi tiga tingkat; nilai antara dan pemecah
  seri; waktu dalam hitungan; pecahan pasti dan satuan; kosong dan tidak dapat
  dihitung; pemeriksaan arah; hitungan terbuka; syarat per aksi dan catatan
  penolakan; hasil hitungan, proyeksi, dan hasil yang dilaporkan. Aturan
  HITUNG-1 s.d. 48.
- `bentuk/08-bukti.md`: tiga macam contoh, nama setempat, hasil yang
  dibandingkan persis, kewajiban contoh, gerbang pembekuan, contoh sebagai
  kontrak antarversi dan antarmodul, uji kesesuaian. Aturan BUKTI-1 s.d. 28.
- `keputusan/0028`–`0041`.
- `bentuk/02-alamat.md`: aturan hitung dan contoh diberi alamat.
- `bentuk/03-nilai.md`, `04-konsep.md`, `07-perubahan.md`, `00-prinsip.md`:
  rujukan ke 06 dan 08; hitungan terbuka di tabel perubahan yang mengubah arti.
- `uji/01-hitung.md`: temuan T18; M1 dan P2 disesuaikan dengan daftar operasi.
- `01-istilah.md`: istilah aturan hitung dan bukti.
- Arah "tingkat" diganti nama menjadi "posisi", supaya tidak tertukar dengan
  tingkat operasi hitung (`03-nilai`, `keputusan/0027`, `uji/01-hitung`).

**Tahap 4, bagian 1 (2026-10-19):** dasar aturan hitung dan uji kertasnya.
- `keputusan/0025`–`0027`: tiga golongan angka; operasi hitung tertutup dan
  bertingkat; arah pada setiap angka.
- `bentuk/03-nilai.md`, `bentuk/04-konsep.md`: arah wajib untuk sifat angka.
  Aturan NILAI-17 dan 18.
- `uji/README.md`, `uji/01-hitung.md`: uji kertas 38 kasus dari 12 domain,
  dengan 17 temuan untuk `06-aturan-hitung`.
- `01-istilah.md`: arah, turunan, penetapan, perkiraan, tingkat kesesuaian.

**Kajian ekosistem (2026-10-19):** bukan bagian standar.
- `kajian/README.md`: apa itu bahan kajian dan susunannya.
- `kajian/01-ekosistem.md`: keputusan yang perlu diambil tentang pemegang
  ekosistem, kekayaan intelektual, lisensi, ‹akar›, nama pemilik, data dan
  hukum, beserta alasan, pilihan, dan bahan risetnya.
- `bentuk/09-kepemilikan.md` ditunda sampai topik-topik kajian diputuskan.

**Tahap 3 (2026-10-17):** nilai, konsep, hubungan.
- `bentuk/03-nilai.md`: tujuh jenis nilai, angka pasti, besaran dan satuan,
  tanggal dan saat, kode bahasa, daftar pilihan terbuka dan tertutup, rujukan.
  Aturan NILAI-1 s.d. 16.
- `bentuk/04-konsep.md`: kartu konsep dan kartu sifat, sifat yang berlaku untuk
  konsep, satu induk, jenis dan peran, label, pemeriksaan per aksi, tanda data
  pribadi [sementara], perubahan yang mengubah arti. Aturan KONSEP-1 s.d. 22.
- `bentuk/05-hubungan.md`: daftar hubungan susunan dan makna, siapa boleh
  menyatakannya, jembatan. Aturan HUBUNGAN-1 s.d. 12.
- `keputusan/0013`–`0024`.
- `bentuk/01-fakta.md`: jenis bukan peran; pertanyaan terbuka tentang hal
  dengan beberapa jenis dijawab di `04-konsep`.
- `bentuk/02-alamat.md`: daftar pilihan diberi alamat.
- `bentuk/07-perubahan.md`: batas "ubah" dan "mengubah arti" dijawab di
  `04-konsep` §2.9.
- `README.md`, `01-istilah.md`: status, tanda [sementara], dan istilah baru.

**Tahap 2 (2026-10-17):** fakta, alamat, perubahan.
- `bentuk/01-fakta.md`: bagian-bagian fakta, hal dan identitasnya, enam ragam
  fakta, aksi dan asal-usul, membaca pada dua waktu, penghitaman
  [sementara], hasil hitungan bukan fakta. Aturan FAKTA-1 s.d. 25.
- `bentuk/02-alamat.md`: apa yang diberi alamat, susunan
  `‹akar›/‹pemilik›/‹modul›/‹nama›` dengan akar [sementara], alamat tanpa
  versi, huruf yang dipakai. Aturan ALAMAT-1 s.d. 12.
- `bentuk/07-perubahan.md`: draf dan versi, jenis perubahan dihitung mesin,
  tanpa hapus, usang dan ditarik, memakai versi persis. Aturan UBAH-1 s.d. 15.
- `keputusan/0005`–`0012`.
- `README.md`: arti tanda [sementara] dan daftarnya.
- `01-istilah.md`: istilah fakta, alamat, dan perubahan.

**Tahap 1 (2026-10-17):** kerangka.
- `README.md`: apa standar ini, cara membaca, peta isi, cara menulis dokumen.
- `00-prinsip.md`: tujuan, cakupan, tiga lapis, dua belas prinsip, tiga cara
  berhubungan dengan standar luar, kata aturan, arti mengikuti standar.
- `01-istilah.md`: istilah awal.
- `keputusan/0001`–`0004`.
