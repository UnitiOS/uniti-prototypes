# 0053. Membaca fakta yang riwayatnya dibetulkan

Tanggal: 2026-10-20
Status: diterima

**Latar**
Uji singkat 7.3 ([`uji/03-uji-singkat.md`](../uji/03-uji-singkat.md) §6)
menemukan tiga penghalang di cara membaca fakta. Rem darurat 0052 berlaku
karena ketiganya ada di `01-fakta`. Ketiganya dibuktikan dengan contoh yang
bisa dijalankan, dan semuanya gagal dengan penghitung acuan sebelumnya:

- **P1. Koreksi atas penggantian.** Tarif 150 diganti 175, lalu 175 dikoreksi
  menjadi 180. 01 §2.5 langkah 3 hanya berkata bahwa penggantian atas sasaran
  juga mengganti koreksinya, bukan sebaliknya. Akibatnya tarif 150 hidup
  kembali di samping 180: dua tarif sekaligus. Hal yang sama terjadi pada
  sifat yang banyak nilainya.
- **P2. Perubahan di tengah riwayat yang baru diketahui belakangan.** Tarif
  100 sejak Januari, diganti 150 sejak November. Belakangan diketahui bahwa
  tarif sudah 120 sejak Juni. Penulis yang wajar mencatatnya sebagai
  penggantian atas tarif Januari, dan FAKTA-14 tidak menolaknya. Hasilnya
  tarif Desember 120 dan 150 sekaligus. Satu-satunya cara yang benar dengan
  aturan lama adalah mengakhiri lalu menggantinya kembali, dan cara itu tidak
  akan ditemukan sendiri oleh penulis mana pun.
- **P3. Koreksi yang menggeser tanggal.** Penerimaan barang 1 Oktober
  dikoreksi menjadi 12 Oktober. Penjualan 10 Oktober kini membuat stok
  negatif, tetapi aksinya diterima, karena KONSEP-18 dan syarat hanya dibaca
  pada waktu berlaku fakta di aksi itu, yaitu 12 Oktober. Waktu 1 Oktober,
  tempat nilainya hilang, tidak diperiksa.

Ketiganya bukan tambahan kemampuan. Riwayat yang dibetulkan adalah inti
standar ini, dan aturannya menghasilkan dua nilai sekaligus, atau menerima
aksi yang melanggar syarat. Ini kesalahan rancangan di aturan baca.

Akarnya sama untuk P1 dan P2: sifat yang satu nilainya dibaca lewat rantai
sasaran. Sasaran sebuah penggantian bisa usang ketika riwayatnya dibetulkan,
sedangkan waktu berlakunya tidak.

**Keputusan**
1. **Sifat yang satu nilainya dibaca sebagai satu garis waktu.** Nilai pada
   *T* adalah fakta bernilai atau pengakhiran yang tersisa dengan waktu
   berlaku paling akhir yang tidak lewat dari *T*. Bila waktu berlakunya sama,
   yang dicatat paling akhir. Bila yang terakhir itu pengakhiran, tidak ada
   nilai. Sasaran penggantian tetap wajib ditulis, tetapi tidak dipakai untuk
   membaca sifat seperti ini.
2. **Sifat yang banyak nilainya tetap dibaca per nilai**, lewat sasaran,
   karena beberapa nilai memang boleh berlaku bersamaan.
3. **Koreksi mengambil tempat sasarannya sepenuhnya**, dua arah. Koreksi atas
   sebuah penggantian juga mengganti sasaran penggantian itu.
4. **FAKTA-14 dipertegas.** Penggantian menyasar nilai yang berlaku pada
   waktu berlakunya sendiri. Koreksi menyasar fakta yang salah, termasuk
   ketika koreksi itu memajukan tanggalnya. Satu aksi tidak boleh mencatat
   dua nilai untuk sifat yang satu nilainya, pada hal dan waktu berlaku yang
   sama.
5. **Waktu yang disentuh aksi** adalah waktu berlaku setiap faktanya,
   ditambah waktu berlaku sasaran setiap koreksi, penarikan, dan
   penghitaman. Ketiganya mengubah keadaan pada waktu sasarannya; penggantian
   dan pengakhiran tidak. KONSEP-18 dan syarat dibaca pada waktu itu, dan
   syarat hanya untuk hal yang pada waktu itu tergolong ke konsepnya.
6. Waktu berlaku penarikan dan penghitaman tidak dibaca, karena sasarannya
   dibuang atau dihitamkan pada setiap waktu. Penulis SEBAIKNYA memakai waktu
   berlaku sasarannya.

**Alternatif**
- *Tetap membaca lewat sasaran, lalu menolak penggantian yang sasarannya
  sudah usang, dan menulis pedoman "akhiri, lalu ganti kembali".* Ditolak:
  aturannya tetap benar, tetapi penulis dipaksa menulis dua fakta yang tidak
  wajar untuk satu perubahan. Penolakannya juga butuh aturan baru per aksi.
  Garis waktu menyelesaikan P1 dan P2 sekaligus, tanpa aturan tolak baru.
- *Garis waktu untuk semua sifat, termasuk yang banyak nilainya.* Ditolak:
  dua nomor telepon yang berlaku bersamaan akan saling menimpa.
- *Mewajibkan waktu berlaku penarikan sama dengan sasarannya.* Ditolak:
  waktu itu tidak dibaca, jadi aturan wajib tidak menambah apa pun.
- *Waktu sasaran setiap fakta ikut disentuh, termasuk penggantian.* Ini
  rumusan pertama, dan pembacaan pemastian menolaknya: penggantian harga biasa
  akan membaca syarat lagi sejak harga pertama dicatat, bertahun-tahun
  sebelumnya, padahal keadaan pada waktu itu tidak berubah.

**Akibat**
- `01-fakta`: §2.5 langkah 3 ditulis ulang dengan tiga contoh, catatan waktu
  berlaku penarikan, FAKTA-14 dipertegas, dan satu alasan di §6.
- `04-konsep`: §2.7 menjelaskan waktu yang disentuh, dan KONSEP-18
  memakainya.
- `06-aturan-hitung`: §2.12 langkah 1 dan 2, HITUNG-38, dan HITUNG-57
  memakai waktu yang disentuh.
- Contoh di 0044 tetap berlaku dengan hasil yang sama.
- Penghitung acuan: `Gudang.berlaku` membaca garis waktu untuk sifat yang
  satu nilainya, dan pemeriksaan per aksi memakai waktu yang disentuh.
  Contohnya di [`uji/acuan/kasus/19-membaca-fakta.md`](../uji/acuan/kasus/19-membaca-fakta.md).
  Enam contoh untuk P1 sampai P3 gagal dengan program sebelumnya. Satu
  contoh lagi membuktikan bahwa penggantian tidak membaca waktu sasarannya.
