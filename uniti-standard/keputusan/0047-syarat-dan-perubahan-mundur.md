# 0047. Hal dan waktu tempat syarat dibaca

Tanggal: 2026-10-20
Status: diterima

**Latar**
06 §2.12 langkah 2 membaca syarat "pada setiap waktu berlaku sesudahnya
tempat fakta tentang hal yang terpengaruh berubah". Tetapi hal yang
terpengaruh belum didefinisikan dengan cara yang bisa dihitung (temuan A18).
Nilai syarat sebelum aksi juga belum punya arti bila syaratnya memakai
`sebelum` atau `aksi_ini` (A31). Ketiganya lolos gerbang temuan (0046).

Langkah 6 penghitung acuan menguji ini dengan enam contoh di
`uji/acuan/kasus/14-syarat-mundur.md`. Dengan program sebelumnya, tiga contoh
gagal:
- penerimaan yang dikoreksi mundur membuat stok negatif pada penjualan
  sesudahnya, tetapi aksi diterima, karena penjualan itu tidak disentuh
  koreksi;
- hal yang sama untuk koreksi sembilan bulan ke belakang;
- pembelian kecil tanpa penyetuju ditolak, karena pembelian besar yang lama
  ikut dibaca dengan penyetuju aksi ini.

Contoh penolakan di 06 §2.12 juga tidak sesuai dengan aturannya (A30): ia
menyebut "tenda T4, 21 Oktober", padahal syarat itu berlaku untuk sewa, dan
21 Oktober hanya ada di dalam ungkapannya.

**Keputusan**
1. **Syarat yang membaca aksi**, yaitu yang memakai `sebelum` atau
   `aksi_ini`, adalah tentang aksi itu sendiri. Ia dibaca hanya untuk hal yang
   disentuh langsung oleh aksi, pada setiap waktu berlaku yang dinyatakan aksi.
   Nilainya sebelum aksi dianggap belum ada, jadi aksi ditolak bila sesudahnya
   syarat itu bernilai tidak. Aturan HITUNG-57.
2. **Syarat lain** dibaca untuk setiap hal dari konsepnya, pada setiap waktu
   berlaku yang dinyatakan aksi dan pada setiap waktu berlaku fakta yang lebih
   kemudian. Dengan begitu koreksi mundur juga diperiksa pada kejadian
   sesudahnya.
3. Hal dan waktu yang hasilnya sama sebelum dan sesudah aksi tidak pernah
   menolak (langkah 3), jadi implementasi boleh melewatinya bila bisa
   membuktikan hasilnya sama.
4. Di antara waktu-waktu itu syarat tidak dibaca. Syarat untuk hari-hari tanpa
   perubahan fakta tetap ditulis dengan `deret`, seperti yang sudah ada di
   §2.12.
5. **Contoh penolakan di §2.12 diperbaiki:** hal dan waktunya "sewa R2,
   15 Oktober", dan pesannya kalimat tetap dari kartu syarat.

**Alternatif**
- *Membaca syarat lagi hanya pada waktu berlaku fakta yang dibaca syarat itu.*
  Ditolak: implementasi harus mencatat fakta mana yang dibaca, dan teks yang
  menjelaskannya panjang. Hasilnya juga bergantung pada cara `dan` dan `atau`
  berhenti menghitung.
- *Membaca syarat hanya pada waktu berlaku aksi.* Ditolak: koreksi mundur
  yang membuat stok negatif pada kejadian sesudahnya akan diterima.
- *Syarat yang membaca aksi dibaca untuk setiap hal dari konsepnya, seperti
  syarat lain.* Ditolak: pembelian lama yang tidak disentuh ikut menolak aksi
  yang tidak ada hubungannya dengannya.

**Akibat**
- `06-aturan-hitung`:
  - §2.12 langkah 1 sampai 3, bagian *Membaca aksi*, dan contoh penolakan;
  - HITUNG-38 disesuaikan, dan HITUNG-57 ditambah;
  - §8 pertanyaan 4 terjawab.
- Contoh tolak P4 di penghitung acuan menyebut waktunya, 15 Oktober.
- Penghitung acuan sudah menjalankan keputusan ini sejak langkah 6, sebagai
  usulan. Kini ditetapkan.
- Biaya membaca syarat lagi untuk koreksi yang sangat jauh ke belakang tetap
  menjadi §8 pertanyaan 6.
