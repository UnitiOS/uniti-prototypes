# 0051. Pelengkap dari isi awal

Tanggal: 2026-10-20
Status: diterima

**Latar**
Tahap 6 menulis isi awal ([`isi/README.md`](../isi/README.md)): templat
kartu, daftar kode, pustaka hitung, dan kamus pertama. Ini pertama kalinya
modul ditulis dalam bentuk lengkap, yaitu bentuk untuk modul yang akan
dibekukan (TULIS-17). Penghitung acuan mendapat pemeriksaan bentuk lengkap,
`program/lengkap.py`.

Daftar kode diputuskan di 0050. Saat menulis isi lainnya, ditemukan satu
celah yang lolos gerbang temuan (0046):

- **I5. Bagian wajib kartu daftar pilihan tidak disebut.** Bagian wajib kartu
  konsep, kartu sifat, sifat hitungan, dan syarat sudah disebut (KONSEP-1,
  KONSEP-3, HITUNG-4, dan HITUNG-37). Untuk daftar pilihan belum ada aturan
  yang menyebutnya. Celah ini muncul saat menulis `CaraBayar` di kamus serta
  `CaraBulat` dan `CaraSisa` di pustaka. Akibatnya dua implementasi bisa
  berbeda pendapat tentang boleh tidaknya sebuah modul dibekukan.

**Keputusan**
1. **Kartu daftar pilihan** wajib memuat alamat, label, dan arti, seperti
   kartu sifat. Aturannya NILAI-19. Pilihan yang ditulis di dalam daftarnya
   tidak punya kartu, sehingga tidak punya bagian wajib.
2. Penghitung acuan kini memeriksa dua aturan yang sudah ada:
   - pilihan dari modul lain hanya boleh masuk ke daftar terbuka (NILAI-13);
   - sifat hanya boleh dinyatakan wajib oleh pemilik konsepnya (KONSEP-8).
3. Ditunda menurut 0046, karena belum ada kasus yang membutuhkannya:
   - jembatan untuk daftar pilihan. Lampiran A menyediakan jembatan untuk
     kartu konsep, kartu sifat, dan pilihan dengan baris kepala
     `pilihan … ke …`, tetapi tidak untuk daftar. HUBUNGAN-11 hanya
     anjuran, jadi tidak ada yang tertahan;
   - versi modul isi. Semua modul isi berversi v0 sampai dibekukan di
     tahap 7.

Temuan berikut termasuk isi, dan ditulis langsung di kamus:
- jumlah pembayaran **tanpa arah**, karena pembayaran yang sama adalah uang
  keluar bagi pembayarnya dan uang masuk bagi penerimanya. Kasus pinjaman
  menulisnya `berkurang`, sedangkan kasus klinik menulisnya `bertambah`;
- Barang adalah **satu jenis barang**, bukan satu benda. Semua kasus
  persediaan, penyewaan, dan manufaktur memakainya begitu.

Satu perbaikan contoh (I3): alamat kamus di dokumen bentuk disamakan dengan
kamus pertama, `uniti/barang/Barang` dan `uniti/umum/nama`.

**Alternatif**
- *Kartu daftar cukup label saja.* Ditolak: arti adalah bagian yang paling
  dibutuhkan pembaca dari organisasi lain, dan kartu sifat sudah mewajibkan
  keduanya.
- *Setiap pilihan juga wajib punya label.* Ditolak: pilihan di dalam daftar
  tidak punya kartu, dan menambah cara tulisnya berarti menambah bentuk
  (lihat 0049, L3).

**Akibat**
- `bentuk/03-nilai.md` §2.6 dan §3: NILAI-19.
- `isi/templat-kartu.md`: kartu daftar pilihan.
- `isi/hitung.md`: pustaka ditulis dalam bentuk lengkap, dan daftarnya
  diberi arti.
- `bentuk/06-aturan-hitung.md` §2.11 dan `lampiran/A-tata-tulis.md` §2.5:
  alamat kamus pada contoh.
