# Perubahan

Riwayat versi Standar Uniti. Versi terbaru di atas.

## v0.1 (sedang ditulis)

**Inti hitung dan pustaka hitung (2026-10-19):** bentuk tetap, cara hitung
menjadi isi.
- `keputusan/0045`. Keputusan 0026, 0041, dan 0044 sebagian diganti.
- `bentuk/06-aturan-hitung.md`:
  - §2.5: daftar operasi menjadi inti hitung, dengan ujian masuk inti; bagian
    baru tentang pustaka hitung.
  - Keluar dari inti: `rata`, `median`, `persentil`, `bulatkan`, `bagi_habis`,
    dan pangkat pecahan. Pengubahan mata uang juga keluar.
  - Operasi baru `kelipatan_bawah`.
  - Hal boleh menjadi kunci `urut`, dan anggota yang sama persis tidak
    memerlukan pemecah seri.
  - Argumen bantu dihitung hanya bila dipakai.
  - Macam alasan *bobot tidak sah* dihapus.
  - Aturan: HITUNG-56 ditambah; HITUNG-22, 23, dan 50 dicabut; HITUNG-9, 10,
    18, dan 51 disesuaikan.
  - Pertanyaan terbuka 10 sampai 13.
- `lampiran/A-tata-tulis.md` §2.7 dan §5: bentuk panggilan inti, dan cara
  memanggil bantu pustaka.
- `01-istilah.md`: inti hitung, pustaka hitung.
- `keputusan/README.md`: status *sebagian diganti oleh*.
- `uji/acuan/`, bukan bagian standar:
  - `percobaan/`: 23 contoh lulus dengan inti, dan 6.400 perbandingan acak
    dengan operasi lama tanpa satu pun hasil yang berbeda;
  - `pustaka/hitung.md`: draf pustaka hitung yang pertama, dengan 7 contoh;
  - `program/` memakai inti. Uji untuk operasi yang keluar dari inti menjadi
    uji pustaka, dengan angka yang sama. 143 uji dan 23 contoh lulus.

**Isi awal (2026-10-20):** tahap 6.
- `isi/`: peta isi dan aturan masuk kamus (`README.md`), templat kartu,
  daftar kode, pustaka hitung yang dipindah dari `uji/acuan/pustaka/`, dan
  kamus pertama: `uniti/pihak`, `uniti/barang`, dan `uniti/pembayaran`.
- `keputusan/0050`: daftar kode sebagai macam daftar ketiga. Pilihannya kode
  dari standar luar, ditulis persis. Daftar satuan beralamat
  `uniti/satuan/Satuan`, sehingga A29 selesai. Bulan dan tahun kalender
  bukan UCUM `mo` dan `a`.
- `keputusan/0051`: kartu daftar pilihan wajib memuat label dan arti
  (NILAI-19).
- `bentuk/02-alamat.md` §2.4, `bentuk/03-nilai.md` §2.3 dan §2.6 (NILAI-12,
  15, dan 19), `bentuk/06-aturan-hitung.md` §2.5 dan §2.11.
- `lampiran/A-tata-tulis.md` §2.4 tidak lagi [sementara]; §2.5, §2.8,
  TULIS-8, dan §8 pertanyaan 4.
- `01-istilah.md`: daftar kode.
- `uji/acuan/`: pemeriksaan bentuk lengkap `program/lengkap.py`, NILAI-13
  dan KONSEP-8 diperiksa, K2 kembali seperti uji kertas, kasus 16 memakai
  kamus pembayaran yang sebenarnya, dan kasus 17 baru. Seluruhnya 139
  contoh dan 172 uji lulus.
- `keputusan/README.md`: 0050 dan 0051.

**Uji lintas domain (2026-10-20):** tahap 5.
- `uji/02-lintas-domain.md`: rencana dan hasil. Empat uji untuk bagian yang
  belum tersentuh: versi baru, pemakai yang pindah versi, perilaku berubah,
  dan laporan gabungan lintas modul. Semuanya lulus tanpa bentuk baru.
- `keputusan/0049`: jembatan ditulis sebagai bagian kartu. Notasi usang dan
  ditarik, jembatan untuk pilihan di dalam daftar, dan menghapus `berlaku
  untuk` ditunda.
- `lampiran/A-tata-tulis.md` §2.8: bagian kartu jembatan, dengan contoh.
- `uji/acuan/`: pembanding versi `program/versi.py`, pembaca jembatan, kasus
  15 dan 16. Seluruhnya 136 contoh dan 160 uji lulus.
- `keputusan/README.md`: 0049.

**Kepemilikan pindah ke v0.2 (2026-10-20):**
- `keputusan/0048`. Keputusan 0004 sebagian diganti.
- `README.md`: `09-kepemilikan` ditunda ke v0.2.
- `uji/01-hitung.md` §7: uji skala dan implementasi kedua di tahap 7.

**Hal dan waktu tempat syarat dibaca (2026-10-20):** temuan A18, A30, dan
A31 dari penghitung acuan.
- `keputusan/0047`.
- `bentuk/06-aturan-hitung.md`:
  - §2.12: syarat yang membaca aksi dibaca hanya untuk hal yang disentuh aksi,
    dan dianggap belum ada sebelum aksi. Syarat lain dibaca untuk setiap hal
    dari konsepnya, pada waktu berlaku aksi dan setiap waktu berlaku fakta
    yang lebih kemudian;
  - §2.12: contoh penolakan diperbaiki;
  - HITUNG-38 disesuaikan, HITUNG-57 ditambah;
  - §8 pertanyaan 4 terjawab.
- `uji/acuan/`: contoh tolak P4 menyebut waktunya; program menyebut aturan
  yang dijalankannya.
- `keputusan/README.md`: 0047.

**Syarat dan perubahan mundur dijalankan mesin (2026-10-20):** langkah 6
penghitung acuan.
- `uji/acuan/kasus/14-syarat-mundur.md`: 6 contoh untuk koreksi mundur,
  termasuk koreksi sembilan bulan ke belakang, dan syarat yang membaca aksi.
  Tiga gagal dengan program sebelumnya (A18, A31).
- Usulan A18 dan A31 dijalankan sementara di program. Semuanya lulus;
  seluruhnya 125 contoh dan 145 uji lulus. Standar belum berubah.

**Gerbang temuan (2026-10-20):** batas supaya bentuk tidak terus membesar.
- `keputusan/0046`: temuan boleh mengubah bentuk hanya bila muncul dari kasus
  dan tentang bentuk. Yang lain menjadi isi, perbaikan contoh, atau ditunda.
  Keadaan yang ditunda tidak dijamin sama antarimplementasi, dan contoh tidak
  boleh bergantung padanya.
- `uji/acuan/README.md`: temuan yang belum diputuskan digolongkan. A18 dan
  A31 lolos dan diputuskan di langkah 6, bersama perbaikan contoh untuk A30;
  A22 s.d. A28 ditunda; A29 adalah isi.
- `keputusan/README.md`: 0046.

**Titik batas dijalankan mesin (2026-10-20):** langkah 5 penghitung acuan.
- Kelima titik batas dari `uji/periksa/01-hitung.md` §5 ditulis sebagai 10
  contoh lengkap di berkas kasus K5, C2, E3, P1, R1, dan O2. Semuanya lulus;
  seluruhnya 119 contoh dan 145 uji lulus.
- Program dan standar tidak berubah. Tidak ada temuan baru.

**Uji kertas dijalankan mesin (2026-10-20):** langkah 4 penghitung acuan.
- `uji/acuan/kasus/01-keuangan.md` sampai `13-di-luar-hitungan.md`: ke-38 kasus
  uji kertas dalam notasi acuan, dengan inti dan pustaka hitung, 86 contoh.
  Semuanya lulus; seluruhnya 109 contoh dan 145 uji lulus.
- K4, K5, K6, dan C2 kini tingkat 2, karena bantu pustaka yang dipakainya
  memakai `lipat`.
- Dua kesalahan program diperbaiki: nol tanpa satuan yang terpilih oleh
  `terbesar`, dan argumen bantu yang dihitung dengan tumpukan aturan yang
  salah.
- Temuan A29 s.d. A32 di `uji/acuan/README.md`, belum diputuskan.
- `uji/01-hitung.md`: catatan bahwa kasusnya sudah dijalankan mesin.

**Pelengkap dari penghitung acuan (2026-10-19):** temuan A1 s.d. A20,
kecuali A18.
- Usulan untuk setiap temuan lebih dulu dijalankan di `uji/acuan/program/`.
  128 uji dan 16 contoh tetap lulus, lalu usulan itu ditetapkan.
- `keputusan/0044`.
- `bentuk/06-aturan-hitung.md`: `bulatkan` untuk angka negatif, `pangkat`
  yang bukan bilangan bulat, `persentil` dengan `p` tetap, `median` hanya
  untuk angka, sama dengan untuk kumpulan tidak berurutan, `semua_benar` dan
  `ada_yang` menghitung semua anggota, `misalkan` dan `kurs` hanya dihitung
  bila dipakai, rentang terbalik, bulan dan tahun hanya untuk tanggal, urutan
  tidak tentu, alasan bagian pertama, sifat hitungan untuk hal yang belum
  tergolong, nol tanpa satuan, total `bagi_habis` yang bukan kelipatan.
  Dua macam alasan baru: waktu terbalik dan urutan tidak tentu. HITUNG-18,
  22, dan 23 dilengkapi; aturan HITUNG-50 s.d. 55.
- `bentuk/01-fakta.md` §2.5: koreksi mengambil tempat sasarannya.
- `bentuk/08-bukti.md`: urutan identitas di contoh, contoh tolak dengan
  beberapa penolakan. Aturan BUKTI-31 dan 32.
- `lampiran/A-tata-tulis.md` §2.7: `p` di `persentil`.
- `uji/acuan/README.md`: temuan baru A21 s.d. A28 yang masih terbuka.

**Penghitung acuan, langkah 3 (2026-10-19):** bukan bagian standar.
- `uji/acuan/program/`: pembaca notasi acuan, penilai pada (*T*, *D*),
  pemeriksaan aksi oleh aturan bentuk dan syarat, dan penjalan contoh.
- `uji/acuan/kasus/00-contoh-bentuk.md`: 16 contoh dari `06` §4, `08` §4, dan
  lampiran A §4, semuanya lulus. Contoh yang di dokumen hanya diceritakan
  ditulis utuh.
- 122 uji, termasuk uji bahwa setiap contoh gagal bila hasilnya diubah. Enam
  temuan baru, A15 s.d. A20.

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
