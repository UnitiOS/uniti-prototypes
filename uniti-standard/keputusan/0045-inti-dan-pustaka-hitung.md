# 0045. Inti hitung dan pustaka hitung

Tanggal: 2026-10-19
Status: diterima

**Latar**
Keputusan 0026 menetapkan daftar operasi sebagai bentuk yang tertutup. Operasi
baru hanya bisa ditambah lewat versi standar. Akibatnya, setiap cara hitung
baru yang dibutuhkan sebuah domain mengubah bentuk, misalnya pembulatan ke
genap atau persentil dengan interpolasi. Ini bertentangan dengan P1 dan P3:
yang seharusnya bertumbuh adalah isinya, sedangkan bentuknya tetap.

Gejalanya terlihat di temuan penghitung acuan. Banyak temuan bukan tentang tata
bahasa hitung, melainkan tentang cara di dalam satu operasi:
- membulatkan angka negatif;
- sisa bagi habis;
- cara persentil;
- median untuk tanggal.

Percobaan di `uji/acuan/percobaan/` menulis `rata`, `median`, `persentil`,
`bulatkan`, `bagi_habis`, dan ubah mata uang sebagai bantu tanpa konsep, hanya
dengan operasi lain. Hasilnya: 23 contoh lulus, dan dari 6.400 masukan acak
tidak satu pun memberi hasil yang berbeda dengan operasi bawaan.

**Keputusan**

*Dua bagian*
1. Operasi hitung dibagi dua:
   - **Inti hitung** adalah bentuk: daftar tertutup di `06` §2.5, sama di semua
     implementasi, dan sangat jarang berubah.
   - **Pustaka hitung** adalah isi: bantu tanpa konsep di modul kamus. Seperti
     isi lainnya, ia beralamat, berversi, dan membawa contoh. Siapa pun boleh
     menulis pustaka di modulnya sendiri.
2. **Ujian masuk inti.** Sebuah operasi masuk inti hanya bila memenuhi
   keduanya:
   - tidak bisa ditulis dari operasi inti lain di tingkat yang sama; dan
   - tidak memuat pilihan cara yang mungkin diambil berbeda oleh domain lain.

   Operasi yang gagal salah satunya ditulis di pustaka.
3. **Implementasi boleh menghitung bantu pustaka dengan caranya sendiri,**
   selama hasilnya sama persis, termasuk macam alasannya (HITUNG-19). Tingkat
   aturan yang memakai bantu pustaka dihitung dari operasi di dalam bantu itu
   (HITUNG-11). `median` dan `persentil`, misalnya, menjadi tingkat 2 karena
   memakai `lipat`.

*Yang keluar dari inti*

4. **`rata`, `median`, `persentil`, `bulatkan`, dan `bagi_habis` keluar dari
   inti.** Arti yang sudah ditetapkan untuk operasi itu di 0041 dan 0044 tidak
   hilang: ia menjadi isi pustaka hitung yang pertama, beserta contohnya.
5. **`ubah` tetap di inti untuk satuan yang faktornya tetap,** misalnya kg ke
   g. Mengubah mata uang memerlukan kurs, yang merupakan fakta, sehingga di
   inti hasilnya tidak dapat dihitung karena satuan tidak cocok. Cara mengubah
   mata uang ditulis di pustaka.
6. **`pangkat` tetap di inti, hanya untuk pangkat bilangan bulat,** karena
   tidak bisa ditulis dengan operasi lain: inti tidak punya perulangan
   sebanyak *n* kali.

   Pangkat pecahan keluar dari daftar sampai ada kasus nyata. Ia memerlukan
   pilihan cara membulatkan, dan juga tidak bisa ditulis dengan inti. Uji
   kertas hanya memakai pangkat bilangan bulat.
7. **Macam alasan *bobot tidak sah* dihapus.** Kegagalan yang diperiksa oleh
   pustaka sendiri memakai `tidak_dapat_dihitung` dengan keterangannya,
   sehingga macam alasannya *dinyatakan aturan*. Daftar macam alasan hanya
   untuk kegagalan inti.

*Yang ditambah atau diperjelas di inti*

8. **`kelipatan_bawah(n, ke: k)`**: kelipatan `k` terbesar yang tidak lebih
   dari `n`. Tanpa operasi ini tidak ada cara membulatkan sama sekali. Semua
   cara pembulatan di pustaka ditulis dari operasi ini. Aturan HITUNG-56.
9. **Argumen bantu dihitung hanya bila dipakai,** seperti `misalkan`. Tanpa
   ini, kurs untuk harga yang sudah dalam rupiah tetap dicari, dan bisa
   membuat hasilnya gagal. HITUNG-51.
10. **Hal boleh menjadi kunci `urut`,** dan diurutkan menurut pemecah seri.
    Dengan ini pemakai pustaka menulis urutannya sendiri, misalnya
    mengurutkan ruang-ruang dari `semua` sebelum sewanya dibagi. HITUNG-18.
11. **Anggota yang seri tetapi sama persis tidak memerlukan pemecah seri,**
    karena urutannya tidak mengubah hasil. Ini memperbaiki 0044 nomor 10.
    Menurut keputusan itu, mengurutkan angka 7 dan 7 dari kumpulan yang tidak
    berurutan tidak dapat dihitung karena urutan tidak tentu. HITUNG-18.

*Aturan*

12. **HITUNG-22, 23, dan 50 dicabut,** karena isinya kini milik pustaka.
    Nomornya tidak dipakai ulang. HITUNG-9, 10, 18, dan 51 disesuaikan.

**Alternatif**
- *Daftar operasi tetap seperti 0026, dan operasi baru ditambah lewat versi
  standar.* Ditolak: setiap kebutuhan domain mengubah bentuk, dan bentuk
  pelan-pelan menjadi bahasa pemrograman lengkap.
- *Isi boleh menambah operasi sendiri ke daftar.* Ditolak: setiap
  implementasi harus mengenal setiap operasi baru, dan arti operasi itu tidak
  dibuktikan oleh contoh.
- *Bantu menerima pengikat (`x: u`) sebagai argumen, seperti operasi.*
  Ditunda: inti menjadi lebih kuat dan lebih sulit diperiksa. Untuk sekarang,
  pemakai menulis `median(tiap(k, x: x.lama))`.
- *`bagi_habis` di pustaka memilih urutan sendiri, seperti operasi lama:
  urutan kumpulan bila berurutan, pemecah seri bila tidak.* Ditolak: inti
  tidak bisa membedakan kumpulan berurutan dan tidak berurutan, dan urutan
  yang berganti diam-diam sulit diperiksa. Pemakai menulis urutannya sendiri.
- *`pangkat` keluar seluruhnya.* Ditolak: pangkat bilangan bulat dipakai di
  uji kertas, untuk cicilan, dan tidak bisa ditulis dengan inti.

**Akibat**
- `06-aturan-hitung`:
  - §2.5 sampai §2.9: daftar operasi menjadi inti, ditambah pustaka hitung;
  - §3: aturan HITUNG-56 ditambah, HITUNG-22, 23, dan 50 dicabut;
  - §5 sampai §8.
- `lampiran/A-tata-tulis` §2.7 dan §5.
- `01-istilah`: inti hitung dan pustaka hitung.
- Keputusan 0026, 0041, dan 0044 sebagian diganti oleh keputusan ini.
- **Pustaka hitung pertama** ditulis di `isi/` pada tahap 6. Sampai saat itu,
  drafnya ada di `uji/acuan/pustaka/hitung.md`, dan draf itu bukan bagian
  standar.
- `uji/01-hitung.md` tetap ditulis dengan operasi lama, sebagai catatan uji
  kertas. Kasusnya ditulis ulang dengan inti dan pustaka di langkah 4
  penghitung acuan.
- Penghitung acuan mengikuti keputusan ini. Uji untuk operasi yang keluar
  dari inti menjadi uji pustaka, dengan angka yang sama.
- Empat pertanyaan terbuka baru di `06` §8:
  - contoh untuk bantu tanpa konsep;
  - jenis parameter dan hasil bantu;
  - pengikat dan argumen bernama untuk bantu;
  - bulan kalender.
