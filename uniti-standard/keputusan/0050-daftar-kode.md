# 0050. Daftar kode

Tanggal: 2026-10-20
Status: diterima

**Latar**
Menurut `03` §2.3, satuan adalah pilihan dari daftar kode, sehingga satuan
juga bisa menjadi nilai, misalnya mata uang asal sebuah kurs. Daftar itu belum
beralamat, jadi kartu sifat dan contoh tidak bisa menyebutnya (temuan A29,
kasus K2).

Saat daftarnya ditulis di `isi/daftar-kode` pada tahap 6, terlihat celah di
bentuk (I1). Kode dari standar luar dipakai persis (P8), misalnya `IDR` dan
`USD`. Padahal nama pilihan wajib huruf kecil (ALAMAT-2). Kodenya juga tidak
bisa dijadikan huruf kecil, karena UCUM membedakan huruf besar dan kecil:
`mm` adalah milimeter dan `Mm` adalah megameter.

Percobaan: daftar `uniti/satuan/Satuan` ditulis sebagai daftar kode, dan K2
ditulis kembali seperti di uji kertas, dengan kurs yang punya mata uang asal
dan tujuan sebagai pilihan. Semua contoh lulus, dan tidak ada cara tulis baru
selain satu kata di baris kepala daftar.

**Keputusan**
1. **Daftar kode** adalah macam daftar ketiga, selain terbuka dan tertutup.
   Daftar kode ditulis `daftar Satuan, kode`. Daftar kode selalu tertutup, dan
   nama pilihannya adalah kode dari standar luarnya, ditulis persis, termasuk
   huruf besar dan kecilnya.
2. **Alamat pilihan daftar kode** sama susunannya dengan pilihan lain: alamat
   modul, lalu kodenya, misalnya `uniti/satuan/IDR`. Untuk daftar kode, nama
   pilihan boleh memuat huruf besar. Kodenya hanya boleh memuat huruf Latin
   dasar dan angka.
3. **Daftar satuan** adalah `uniti/satuan/Satuan` di `isi/daftar-kode`. Isinya
   kode mata uang ISO 4217, kode satuan UCUM, dan dua kode milik Uniti:
   `bulan` dan `tahun` kalender. `satuan(n)` memberi pilihan dari daftar
   ini. Kode dipilih karena dibutuhkan, dan kode baru ditambahkan lewat versi
   baru daftar itu. Itu perubahan isi, bukan bentuk.
4. **Cara menulis satuan di notasi acuan.** Lima satuan lama waktu ditulis
   dengan nama Indonesia: `detik`, `menit`, `jam`, `hari`, dan `minggu`,
   untuk kode UCUM `s`, `min`, `h`, `d`, dan `wk`. Satuan lain ditulis dengan
   kodenya. Nama zona waktu `WIB`, `WITA`, dan `WIT` juga cara menulis. Zona
   waktu lain ditulis sebagai selisih dari UTC. Lampiran A §2.4 tidak lagi
   bertanda [sementara].
5. **Bulan dan tahun kalender bukan `mo` dan `a`.** Di UCUM keduanya panjang
   rata-rata, 30,4375 hari dan 365,25 hari. Padanan yang ditulis di lampiran
   A §2.4 keliru, dan dihapus (I2).
6. Ditunda menurut 0046, karena belum ada kasus yang membutuhkannya:
   - versi daftar kode yang berlaku bagi modul yang menulis satuan tanpa
     memakai `uniti/satuan`. Sampai diputuskan, contoh hanya memakai kode
     yang ada di versi pertama;
   - kode yang memuat tanda selain huruf dan angka, misalnya UCUM `[in_i]`;
   - alamat daftar bahasa dan negara.

**Alternatif**
- *Kode ditulis huruf kecil, `idr`.* Ditolak: UCUM membedakan huruf besar dan
  kecil, dan kodenya tidak lagi sama dengan standar luarnya.
- *Nama Indonesia sebagai kode, `uniti/satuan/hari`, dengan jembatan ke UCUM.*
  Ditolak: daftar kode dibuat ulang (P8), dan alamat permanen terikat pada
  satu bahasa. Nama Indonesia tetap dipakai sebagai cara menulis.
- *ALAMAT-2 dilonggarkan untuk semua pilihan.* Ditolak: hanya daftar kode
  yang membutuhkannya.
- *Nilai dari daftar kode tanpa alamat, sebagai pasangan standar dan kode.*
  Ditolak: nilai pilihan wajib berupa alamat (NILAI-14), sehingga perlu
  bentuk nilai baru.

**Akibat**
- `bentuk/02-alamat.md` §2.4: huruf untuk pilihan daftar kode.
- `bentuk/03-nilai.md` §2.3 dan §2.6: daftar kode sebagai macam daftar
  ketiga, dan alamat daftar satuan. NILAI-12 disesuaikan.
- `bentuk/06-aturan-hitung.md` §2.5: `satuan(n)` memberi pilihan dari
  `uniti/satuan/Satuan`.
- `lampiran/A-tata-tulis.md` §2.4, §2.8, TULIS-8, dan §8 pertanyaan 4.
- `isi/daftar-kode.md`: daftar satuan dan besaran.
- Penghitung acuan membaca daftar kode, memeriksa NILAI-13, dan menjalankan
  K2 dengan kurs yang mata uangnya pilihan. A29 selesai.
