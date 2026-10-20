# 0054. Pilihan penghitung acuan yang dipindah ke teks

Tanggal: 2026-10-20
Status: diterima

**Latar**
Uji singkat 7.3 ([`uji/03-uji-singkat.md`](../uji/03-uji-singkat.md) §6)
menemukan tujuh penghalang, P4 sampai P10, yang bukan kesalahan rancangan.
Teksnya bisa dibaca dengan dua cara, dan penghitung acuan sudah memilih salah
satunya tanpa menuliskannya. Dua implementasi yang hanya membaca teks bisa
memberi hasil berbeda (penghalang H1 di 0052). Di dua tempat, P7 untuk
kumpulan tanpa urutan dan P9, penghitung acuan sendiri belum memberi satu
hasil pasti.

Saat memperbaikinya, ditemukan dua hal lagi:

- KONSEP-6 juga diperiksa untuk penarikan. Akibatnya, catatan yang salah
  tidak bisa ditarik seluruhnya dalam satu aksi, karena jenisnya ikut ditarik
  dan sifat-sifatnya tidak lagi berlaku untuk jenis apa pun.
- Penghitung acuan belum memeriksa FAKTA-10. Contoh di
  `uji/acuan/kasus/14-syarat-mundur.md` memakai penggantian dengan waktu
  berlaku yang sama dengan sasarannya. Seharusnya itu koreksi.

**Keputusan**
1. **P4. KONSEP-6 dan NILAI-16** hanya untuk fakta yang menyatakan nilai,
   dibaca pada waktu berlaku fakta itu. Penarikan, pengakhiran, dan
   penghitaman tidak diperiksa. Sifatnya cukup berlaku untuk satu jenis
   subjeknya; hal yang pada waktu itu belum punya jenis tidak punya sifat
   yang berlaku.
2. **P5. `selisih` dalam bulan** adalah *n* terbesar sehingga `a + n bulan`
   tidak lewat dari `b`, dengan `a + n bulan` digeser langsung dari `a`,
   bukan sebulan demi sebulan. Bila `b` sebelum `a`, hasilnya
   −`selisih(b, a, bulan)`.
3. **P6. Potongan `deret`** dihitung dari awal rentang, dan potongan terakhir
   berhenti di akhir rentang.
4. **P7. Urutan dan alasan.**
   - Hal dengan beberapa fakta jenis yang berlaku memakai yang paling awal
     untuk pemecah seri, apa pun konsep yang ditanya.
   - Identitas dibandingkan sebagai teks, huruf demi huruf menurut nomor
     Unicode, seperti BUKTI-31.
   - Kumpulan yang tidak berurutan dan anggotanya bukan hal, misalnya hasil
     `sumbangan`, tidak punya urutan hitung. Semua anggotanya dihitung, dan
     yang dilaporkan adalah macam alasan yang paling atas di tabel 06 §2.9.
5. **P8. Sifat yang banyak nilainya** menghasilkan kumpulan. Tanpa nilai,
   hasilnya kumpulan tanpa anggota, bukan kosong. Pemeriksaannya dengan
   `banyaknya`, bukan `ada`. Untuk hal yang pada *T* tidak tergolong ke
   konsepnya, HITUNG-54 tetap berlaku: hasilnya kosong.
6. **P9. Satuan yang berbeda tidak saling meniadakan**, walaupun besarannya
   sama. IDR/hari × jam tidak bersatuan IDR, dan hitungan uang dengan hasil
   seperti itu salah tulis.
7. **P10. Syarat yang hasilnya kosong** diperlakukan sebagai tidak terpenuhi,
   dengan macam alasan nilai kosong.
8. Penghitung acuan memeriksa FAKTA-10 saat membaca contoh, dan kasus 14
   memakai koreksi.

**Alternatif**
- *Membiarkan pilihan ini di program saja, karena program adalah acuan.*
  Ditolak: penghitung acuan bukan bagian dari standar
  ([`uji/acuan/README.md`](../uji/acuan/README.md)). Implementasi lain hanya
  membaca teks dan contoh.
- *P7: memakai urutan tulisan modul untuk sumbangan.* Ditolak: urutan
  pemasangan modul bukan bagian bentuk, dan bisa berbeda antarorganisasi.
- *P9: membiarkan jam dan hari saling meniadakan, karena besarannya sama.*
  Ditolak: mesin harus mengubah jam ke hari tanpa ditulis, padahal menurut
  06 §2.8, 1 kg + 500 g pun tidak dapat dihitung kecuali diubah dulu di
  aturan.
- *P10: syarat yang kosong dianggap terpenuhi.* Ditolak: aksi akan lolos
  justru ketika nilai yang diperiksa belum ada.

**Akibat**
- `01-fakta`: FAKTA-10 tidak berubah, tetapi kini diperiksa.
- `03-nilai`: NILAI-16.
- `04-konsep`: §2.7 dan KONSEP-6.
- `06-aturan-hitung`: §2.6 pemecah seri, §2.7 satuan waktu, §2.8 satuan,
  §2.9 kosong dan alasan, §2.12 langkah 5, HITUNG-8, HITUNG-24, HITUNG-39,
  dan HITUNG-52.
- Penghitung acuan berubah hanya untuk P4, P7 bagian kumpulan tanpa urutan,
  P9, dan FAKTA-10. Pilihan lain sudah dijalankannya.
- Contohnya di [`uji/acuan/kasus/19-membaca-fakta.md`](../uji/acuan/kasus/19-membaca-fakta.md)
  (P4), [`uji/acuan/kasus/20-pilihan-tertulis.md`](../uji/acuan/kasus/20-pilihan-tertulis.md),
  dan dua uji di `uji/acuan/operasi/uji_hitung.py`, untuk sumbangan dan
  satuan.
