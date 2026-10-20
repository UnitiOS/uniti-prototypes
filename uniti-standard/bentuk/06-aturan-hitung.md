# Aturan hitung

Status: draf

## 1. Tujuan

Organisasi membutuhkan angka yang tidak dicatat langsung: saldo, stok, total
tagihan, harga pokok, pajak. Bentuk aturan hitung menetapkan cara angka itu
diturunkan dari fakta, sehingga hasilnya sama di implementasi mana pun, bisa
ditelusuri ke fakta asalnya, bisa dibaca pada dua waktu seperti fakta, dan
bisa disusun bersama oleh modul dari pembuat yang berbeda.

## 2. Definisi

### 2.1 Tiga golongan angka

Setiap angka atau nilai yang tidak dicatat langsung tergolong ke salah satu
dari tiga golongan ([`keputusan/0025`](../keputusan/0025-tiga-golongan-angka.md)):

| Golongan | Ciri | Contoh | Tempatnya |
|---|---|---|---|
| **Turunan** | Dari fakta, aturan, dan waktu yang sama, hasilnya selalu sama | saldo, stok, harga pokok, penyusutan, pajak | Aturan hitung. Hasilnya bukan fakta |
| **Penetapan** | Ada pilihan yang diambil seseorang | pembayaran ini melunasi faktur yang mana; nomor faktur; harga khusus | Fakta, dicatat lewat aksi |
| **Perkiraan** | Hasil model, tebakan, atau pencarian solusi | ramalan penjualan, skor risiko, jadwal terbaik | Fakta, dicatat lewat aksi dengan pelaku mesin atau AI |

Dokumen ini hanya mengatur **turunan**.

Batas antara turunan dan penetapan: **kebijakan yang tetap adalah turunan,
pilihan per kejadian adalah penetapan.** "Pembayaran selalu melunasi cicilan
tertua lebih dulu" adalah turunan dan ditulis sebagai aturan hitung. "Pelanggan
memilih membayar faktur F-12" adalah penetapan dan dicatat sebagai fakta.

### 2.2 Tiga macam aturan

Aturan hitung ditulis di sebuah modul, dan setiap aturan punya alamat
([`02-alamat.md`](02-alamat.md)). Ada tiga macam:

| Macam | Artinya | Hasilnya |
|---|---|---|
| **Sifat hitungan** | Sifat yang nilainya selalu dihitung, tidak pernah dicatat | Salah satu dari tujuh jenis nilai ([`03-nilai.md`](03-nilai.md) §2.1) |
| **Bantu** | Hasil antara yang dipakai aturan lain | Nilai apa pun, termasuk nilai antara (§2.6) |
| **Syarat** | Aturan ya/tidak yang diperiksa setiap kali ada aksi (§2.12) | Ya atau tidak |

Selain itu ada **sumbangan**: bagian dari sifat hitungan terbuka milik orang
lain, yang ditulis di modul penyumbangnya (§2.11).

### 2.3 Sifat hitungan

Sifat hitungan **dibaca seperti sifat lain**. Pertanyaan "berapa total bayar
sewa R1?" diajukan dengan cara yang sama seperti "siapa pelanggan sewa R1?",
pada waktu berlaku *T* dan diketahui per *D*. Bedanya, nilainya selalu dihitung
dari aturannya, dan tidak pernah boleh dicatat sebagai fakta
([`01-fakta.md`](01-fakta.md), FAKTA-4).

Sifat hitungan memakai **kartu sifat** yang sama ([`04-konsep.md`](04-konsep.md)
§2.2), ditambah tiga bagian:

| Bagian kartu | Artinya | Wajib? |
|---|---|---|
| **Aturan** | Ungkapan yang menghitung nilainya (§2.4) | wajib |
| **Parameter** | Nilai yang diberikan penanya, misalnya periode | boleh |
| **Terbuka atau tertutup** | Apakah modul lain boleh menyumbang (§2.11) | wajib |

Sebuah sifat hitungan **berlaku untuk tepat satu konsep**, beserta turunannya.
Seperti sifat lain, ia boleh ditulis oleh siapa pun di modulnya sendiri untuk
konsep milik siapa pun, dan hanya berlaku bagi organisasi yang memasang modul
itu ([`04-konsep.md`](04-konsep.md) §2.3).

Karena sifat hitungan dibaca seperti sifat, **hitungan di atas hitungan**
berlaku dengan sendirinya: total sewa memakai total bayar, yang memakai tarif.

### 2.4 Cara menulis aturan

Aturan ditulis sebagai **ungkapan** yang hanya memakai operasi di §2.5. Contoh:

```
hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup:
  ini.barang.tarif_harian × lama(ini.masa, hari)

bantu Sewa.masa : rentang:
  rentang(ini.mulai, ini.selesai)

syarat Sewa.tidak_bentrok:
  banyaknya(semua(Sewa, s: s ≠ ini dan s.barang = ini.barang
                          dan ada(irisan(s.masa, ini.masa)))) = 0
```

- `Sewa.total_bayar` adalah cara singkat menulis sifat
  `rudi/penyewaan/total_bayar` yang berlaku untuk konsep `rudi/penyewaan/Sewa`.
  Nama singkat dicari di modul itu sendiri dan di modul yang dipakainya.
- Di dalam tanda kurung ditulis jenis nilai hasilnya, lalu besaran dan arahnya
  bila hasilnya angka.
- Hitungan dengan parameter ditulis `hitungan Karyawan.gaji(bulan) : …`.

Notasi di dokumen ini adalah **notasi acuan**, dipakai di standar, di contoh,
dan di uji. Yang distandarkan adalah operasinya dan artinya. Format
penyimpanan lain, misalnya YAML atau RDF, boleh dipakai bila artinya sama
persis. Cara menulisnya dirinci di
[`lampiran/A-tata-tulis.md`](../lampiran/A-tata-tulis.md).

### 2.5 Daftar operasi: inti dan pustaka

Daftar operasi di bawah adalah **inti hitung**: bentuk, tertutup, dan sama di
semua implementasi ([`keputusan/0026`](../keputusan/0026-operasi-bertingkat.md),
[`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)). Operasi
disusun dari balok, bukan dari pola bisnis, dan dibagi tiga **tingkat**.

Sebuah operasi masuk inti hanya bila memenuhi keduanya:

- tidak bisa ditulis dari operasi inti lain di tingkat yang sama; dan
- tidak memuat pilihan cara yang mungkin diambil berbeda oleh domain lain.

Cara hitung lain, misalnya rata-rata, median, cara membulatkan, atau cara
membagi tanpa sisa, adalah isi. Ia ditulis di **pustaka hitung**, di akhir
bagian ini.

**Tingkat 1: dasar**

| Golongan | Operasi | Artinya |
|---|---|---|
| **Ambil** | `ini` | Hal yang sedang ditanya |
| | `x.s` | Nilai sifat `s` dari hal `x` pada *T*. Bila tidak ada nilai, hasilnya **kosong** (§2.9). Untuk sifat yang banyak nilainya, hasilnya kumpulan, yang boleh tanpa anggota |
| | `x.a.b` | Ikuti rujukan: nilai sifat `b` dari hal yang dirujuk `x.a` |
| | `T` | Waktu berlaku yang ditanyakan (§2.7) |
| | `satuan(n)` | Satuan sebuah angka, sebagai pilihan dari daftar kode `uniti/satuan/Satuan` ([`03-nilai.md`](03-nilai.md) §2.3) |
| | nilai tetap | Angka, teks, tanggal, pilihan, atau lama yang ditulis langsung: `10.000.000 IDR`, `manajer`, `1 bulan` |
| | `sumbangan` | Hanya di aturan hitungan terbuka: kumpulan hasil semua sumbangan untuk `ini`, dari modul yang dipasang (§2.11). Kumpulan ini tidak berurutan |
| **Kumpulkan** | `semua(K, x: kondisi)` | Semua hal yang tergolong ke konsep `K` atau turunannya pada *T*, dan memenuhi kondisi. Kondisi boleh dihilangkan |
| | `satu(k)` | Satu-satunya anggota kumpulan `k`. Bila anggotanya tidak tepat satu, tidak dapat dihitung |
| | `tiap(k, x: u)` | Kumpulan baru: `u` untuk setiap anggota `x` |
| | `gabung(k, x: u)` | Seperti `tiap`, untuk `u` yang berupa kumpulan; hasilnya disatukan menjadi satu kumpulan |
| | `kelompokkan(k, menurut: x: u)` | Kumpulan kelompok. Setiap kelompok adalah rekaman berisi `kunci` dan `anggota` |
| **Ringkas** | `jumlah(k, x: u)` | Jumlah `u` untuk semua anggota. Kumpulan kosong: 0 |
| | `banyaknya(k)` | Banyaknya anggota. Kumpulan kosong: 0 |
| | `terkecil(k, x: u)`, `terbesar(k, x: u)` | Nilai terkecil atau terbesar. Juga boleh untuk dua nilai: `terkecil(a, b)` |
| | `semua_benar(k, x: kondisi)` | Ya bila kondisinya ya untuk setiap anggota. Kumpulan kosong: ya. Semua anggota selalu dihitung, berbeda dengan `dan` |
| | `ada_yang(k, x: kondisi)` | Ya bila kondisinya ya untuk minimal satu anggota. Kumpulan kosong: tidak. Semua anggota selalu dihitung, berbeda dengan `atau` |
| **Hitung** | `+`, `−`, `×`, `÷` | Dengan angka pasti (§2.8) |
| | `pangkat(a, n)` | `a` pangkat `n`, untuk `n` bilangan bulat |
| | `kelipatan_bawah(n, ke: k)` | Kelipatan `k` terbesar yang tidak lebih dari `n`: `kelipatan_bawah(−4,8 kg, ke: 0,5 kg)` = −5 kg. `k` lebih dari nol dan bersatuan sama dengan `n`. Semua cara membulatkan ditulis dari operasi ini |
| **Waktu** | `rentang(a, b)` | Rentang dari `a` sampai **sebelum** `b` (§2.7). Bila `b` sebelum `a`, tidak dapat dihitung karena waktu terbalik |
| | `selisih(a, b, satuan)` | Lama dari `a` ke `b`, sebagai angka bersatuan lama waktu |
| | `a + lama`, `a − lama` | Tanggal atau saat yang digeser |
| | `lama(r, satuan)` | Panjang sebuah rentang, sebagai angka bersatuan lama waktu |
| | `irisan(r1, r2)` | Bagian yang sama dari dua rentang. Bila tidak beririsan, kosong |
| | `deret(r, langkah: …)` | Rentang `r` dipotong menjadi rentang-rentang kecil berurutan |
| | `dalam` | `t dalam r`: waktu `t` ada di rentang `r`. `x dalam k`: `x` anggota kumpulan `k` |
| | `pada(t, u)` | Ungkapan `u` dibaca pada waktu berlaku `t`, bukan pada *T* |
| | `riwayat(x.s, dalam: r)` | Nilai-nilai sifat yang dicatat `x.s` selama rentang `r`, masing-masing dengan rentang berlakunya, dipotong ke `r` |
| **Pilih** | `jika … maka … selain itu …` | Hanya cabang yang terpilih yang dihitung |
| | `=`, `≠`, `<`, `≤`, `>`, `≥` | Perbandingan. Dua rekaman sama bila nama bagian-bagiannya sama dan setiap bagiannya sama. Dua kumpulan berurutan sama bila anggotanya sama, dengan urutan yang sama. Bila salah satu kumpulan tidak berurutan, urutan tidak dilihat: keduanya sama bila setiap anggota muncul sama banyak di keduanya |
| | `dan`, `atau`, `bukan` | Dibaca dari kiri. Bila sisi kiri sudah menentukan hasilnya, sisi kanan tidak dihitung |
| | `ada(u)` | Ya bila `u` tidak kosong |
| | `misalkan nama = u` | Memberi nama pada hasil antara, untuk dipakai di ungkapan berikutnya. `u` hanya dihitung bila namanya dipakai |
| | `tidak_dapat_dihitung(keterangan)` | Menyatakan bahwa hasilnya tidak dapat dihitung (§2.9) |
| **Satuan** | `ubah(n, ke: satuan)` | Mengubah ke satuan yang faktornya tetap, misalnya kg ke g. Mata uang tidak bisa diubah di inti, karena kursnya fakta: hasilnya tidak dapat dihitung karena satuan tidak cocok |
| **Nilai antara** | `{a: …, b: …}`, `r.a`, `r dengan a = …` | Membuat rekaman, membaca bagiannya, membuat salinan dengan satu bagian diganti |
| | `[…]`, `tambah_akhir(k, x)` | Membuat kumpulan berurutan, menambah satu anggota di akhir |
| | `r.mulai`, `r.selesai` | Awal sebuah rentang, dan waktu pertama sesudah rentang itu |
| **Syarat** | `sebelum(u)` | Ungkapan `u` dibaca seperti sebelum aksi yang sedang diperiksa. Hanya di syarat |
| | `aksi_ini.pelaku`, `aksi_ini.penyetuju` | Asal-usul aksi yang sedang diperiksa. Hanya di syarat |

**Tingkat 2: urut dan lipat**

| Operasi | Artinya |
|---|---|
| `lipat(k, urut: x: u, awal: a, langkah: (keadaan, x): …)` | Mulai dari keadaan `a`, lalu untuk setiap anggota menurut urutan, hitung keadaan berikutnya. Hasilnya keadaan terakhir |

Dengan `lipat`, aturan bisa menghitung saldo berjalan, FIFO, rata-rata
bergerak, alokasi berurutan, dan plafon yang terpakai sedikit demi sedikit.
`median` dan `persentil` di pustaka hitung juga ditulis dengan `lipat`.

**Tingkat 3: rekursi terbatas**

Sebuah sifat hitungan atau bantu boleh memakai dirinya sendiri, untuk **hal
lain**, pada *T* dan *D* yang sama, dengan parameter yang sama. Contohnya biaya
standar sebuah barang yang menjumlahkan biaya standar komponen-komponennya.
Dua aturan yang saling memakai juga terhitung rekursi.

Bila perhitungan kembali ke hal yang sama sebelum selesai, hasilnya **tidak
dapat dihitung, karena putaran**, beserta rantainya ("sepeda → roda →
sepeda"). Karena banyaknya hal pada (*T*, *D*) terbatas, rekursi seperti ini
pasti selesai.

**Tingkat sebuah aturan** dihitung mesin dari operasi yang dipakainya,
termasuk operasi di aturan lain yang dibacanya. Implementasi menyatakan
tingkat yang didukungnya ([`08-bukti.md`](08-bukti.md) §2.9).

**Pustaka hitung**

Pustaka hitung adalah bantu tanpa konsep di modul kamus, yang ditulis hanya
dengan inti ([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)).
Seperti isi lainnya, ia beralamat, berversi, dan membawa contoh. Pemakainya
menyebut modul pustaka dengan versi persis (HITUNG-17), lalu memanggil
bantunya dengan nama.

Siapa pun boleh menulis pustaka di modulnya sendiri. Cara hitung baru,
misalnya pembulatan ke genap, ditambahkan di pustaka tanpa mengubah bentuk.

Pustaka hitung yang pertama, `uniti/hitung`:

| Bantu | Artinya |
|---|---|
| `rata(k)` | Jumlah dibagi banyaknya |
| `median(k)` | Nilai tengah. Bila banyaknya genap, rata-rata dua nilai tengah |
| `persentil(k, p)` | Peringkat terdekat: anggota ke-⌈p × banyaknya⌉ setelah diurutkan, dengan 0 < p ≤ 1 |
| `bulatkan(n, ke, cara)` | Membulatkan ke kelipatan `ke`. Cara `biasa` (setengah menjauhi nol), `ke_atas` (ke bilangan yang lebih besar), atau `ke_bawah` (ke yang lebih kecil), juga untuk angka negatif |
| `bagi_habis(total, daftar, ke, sisa)` | Membagi total menurut bobot, dengan jumlah bagian tepat sama dengan total (§2.8) |
| `ubah_uang(n, ke, kurs)` | Mengubah mata uang dengan kurs dari fakta. Kurs hanya dibaca bila mata uangnya berbeda |

Drafnya, beserta contoh, ada di
[`isi/hitung.md`](../isi/hitung.md).

Implementasi boleh menghitung bantu pustaka dengan caranya sendiri, selama
hasilnya sama persis, termasuk macam alasannya (HITUNG-19). Tingkat aturan
yang memakainya dihitung dari operasi di dalam bantu itu (HITUNG-11).
`median` dan `persentil` memakai `lipat`, sehingga tingkat 2.

### 2.6 Nilai antara

Di dalam aturan, dan sebagai hasil bantu, boleh dipakai nilai yang bukan
jenis nilai:

| Nilai antara | Contoh |
|---|---|
| **Kumpulan** | hasil `semua`, `tiap`, `deret`, `riwayat`; `[…]` |
| **Rekaman** | `{jumlah: 10, harga: 100.000 IDR}`; setiap kelompok dari `kelompokkan` |
| **Rentang** | `rentang(ini.mulai, ini.selesai)` |

Nilai antara **tidak pernah** menjadi nilai sifat hitungan dan tidak pernah
dicatat. Masa sewa, misalnya, dicatat sebagai dua sifat tanggal, dan rentangnya
dibentuk di aturan, seperti `Sewa.masa` di §2.4.

**Urutan kumpulan.** Kumpulan dari `semua` dan `kelompokkan` tidak punya
urutan, sehingga `lipat` atasnya wajib menyebut `urut`. Kumpulan dari `deret`,
`riwayat`, `[…]`, dan `tambah_akhir` sudah berurutan, dan `urut` boleh
dihilangkan. Ringkasan seperti `jumlah` tidak bergantung pada urutan.

**Pemecah seri.** Bila dua anggota sama menurut `urut`, urutannya ditentukan
oleh, berturut-turut:

1. waktu berlaku fakta jenis hal itu;
2. waktu dicatat fakta itu;
3. identitas hal itu, dibandingkan sebagai teks, huruf demi huruf menurut
   nomor Unicode-nya.

Bila sebuah hal punya beberapa fakta jenis yang berlaku pada *T*, yang dipakai
adalah yang waktu berlakunya paling awal, lalu yang dicatat paling awal, apa
pun konsep yang sedang ditanya. Pelanggan yang lebih dulu menjadi pemasok
diurutkan menurut fakta jenis Pemasok-nya.

Dengan begitu FIFO dan alokasi berurutan memberi hasil yang sama di
implementasi mana pun, termasuk untuk dua kejadian pada tanggal yang sama.

**Hal sebagai kunci.** Kunci `urut` boleh berupa hal, dan hal-hal itu
diurutkan menurut pemecah seri. Misalnya `urut: d: d.ruang` untuk rekaman yang
menyebut ruang, sebelum sewa gedung dibagi ke ruang-ruang itu.

**Urutan tidak tentu.** Pemecah seri hanya ada untuk hal. Anggota yang bukan
hal, misalnya kelompok dari `kelompokkan` atau hasil `sumbangan`, di kumpulan
yang tidak berurutan, tidak punya urutan pasti. Bila urutannya diperlukan,
yaitu `lipat` dengan anggota yang sama menurut `urut`, hasilnya tidak dapat
dihitung karena urutan tidak tentu. Kecualinya anggota yang sama persis,
misalnya dua angka 7: urutannya tidak mengubah hasil, sehingga tidak
memerlukan pemecah seri.

### 2.7 Waktu dalam hitungan

**Dua waktu.** Hasil sebuah sifat hitungan selalu ditanyakan pada (*T*, *D*):

- setiap `x.s` dibaca pada *T*, menurut fakta yang diketahui per *D*
  ([`01-fakta.md`](01-fakta.md) §2.5);
- `pada(t, u)` mengganti *T* untuk ungkapan `u`. Bila `t` berupa rentang,
  dibaca pada awalnya;
- *D* **tidak pernah berganti** di dalam aturan.

**Tanpa "sekarang".** Aturan tidak bisa membaca jam atau tanggal hari ini.
Bila yang ditanyakan adalah keadaan hari ini, penanyanya yang memberikan
*T* = hari ini. Aturan boleh memakai `T` sebagai nilai, misalnya untuk
menjumlah penyusutan bulan-bulan yang sudah dimulai pada *T*.

**Hal yang ada pada T.** `semua(K, …)` hanya mengambil hal yang fakta jenisnya
berlaku pada *T*. Karena itu fakta tentang sebuah kejadian sebaiknya berlaku
sejak kejadiannya: pengeluaran 9 Oktober belum ikut terhitung dalam saldo per
6 Oktober, tanpa saringan tanggal. Pedoman rinci untuk setiap konsep ada di
kamus.

Begitu juga sifat hitungan: bila ditanyakan untuk hal yang pada *T* belum
atau tidak lagi tergolong ke konsepnya, hasilnya **kosong**, seperti sifat
tanpa fakta. Total sebuah sewa pada hari sebelum sewa itu dicatat berlaku,
misalnya, kosong.

**Rentang setengah terbuka.** `rentang(a, b)` berisi `a` sampai **sebelum**
`b`. Sewa 10–13 Oktober dan sewa 13–15 Oktober tidak beririsan, dan tidak ada
hari yang terhitung dua kali.

**Satuan waktu.**

- `lama` dan `selisih` dalam hari, jam, menit, dan detik dihitung persis.
- Dalam bulan atau tahun, `selisih(a, b, bulan)` adalah *n* terbesar
  sehingga `a + n bulan` tidak lewat dari `b`. 31 Januari sampai 28 Februari
  adalah 1 bulan; 31 Januari sampai 27 Februari adalah 0 bulan. Bila `b`
  sebelum `a`, `selisih(a, b, bulan)` = −`selisih(b, a, bulan)`.
  Tahun sama dengan 12 bulan.
- `tanggal + n bulan` jatuh pada tanggal yang sama *n* bulan kemudian,
  langsung dari tanggal itu. Bila tanggal itu tidak ada, jatuh pada hari
  terakhir bulan itu: 31 Januari + 1 bulan = 28 atau 29 Februari, dan
  31 Januari + 2 bulan = 31 Maret.
- Bulan dan tahun **hanya untuk tanggal**. Saat tidak digeser dengan bulan
  atau tahun, dan selisih dua saat tidak dihitung dalam bulan atau tahun.
- Tanggal hanya digeser dengan hari utuh, minggu, bulan, atau tahun.
  `tanggal + 12 jam` tidak punya arti.
- Selain itu hasilnya tidak dapat dihitung karena satuan tidak cocok.
- Potongan `deret(r, langkah: s)` dihitung dari awal `r`: potongan ke-*k*
  mulai pada awal `r` + *k* × `s`, bukan dari potongan sebelumnya. Potongan
  terakhir berhenti di akhir `r`, jadi bisa lebih pendek. Deret bulanan dari
  31 Januari mulai 31 Januari, 28 Februari, dan 31 Maret.
- Tanggal yang dibandingkan atau digabung dengan saat dibaca sebagai awal hari
  itu menurut zona waktu baku organisasi ([`03-nilai.md`](03-nilai.md),
  NILAI-10).

**Periode.** Aturan boleh menerima rentang sebagai parameter, misalnya
`pendapatan(periode)`. Pendapatan Oktober adalah jumlah penjualan yang
tanggalnya ada di rentang 1 Oktober sampai sebelum 1 November.

**`pada` dan `riwayat`.**

- `pada` boleh dipakai untuk sifat yang dicatat maupun sifat hitungan:
  `pada(h.tanggal, ini.kontrak.upah_per_jam)`.
- `riwayat` hanya untuk sifat yang dicatat. Riwayat sebuah sifat hitungan
  ditulis dengan `deret` dan `pada`.

### 2.8 Angka dalam hitungan

**Pecahan pasti.** Di dalam aturan, angka dihitung sebagai **pecahan pasti**.
1.000.000 ÷ 3 disimpan sebagai sepertiga juta, bukan sebagai 333.333,33.
Akibatnya urutan menjumlah tidak pernah mengubah hasil, dan tidak ada sisa
pembulatan yang muncul diam-diam.

**Hasil wajib berujung.** Nilai sifat hitungan adalah angka
([`03-nilai.md`](03-nilai.md) §2.2), sehingga harus bisa ditulis sebagai
desimal yang berujung. Bila hasil akhirnya pecahan tak berujung, misalnya
135.000.000 ÷ 31, aturannya wajib membulatkan. Tanpa itu, hasilnya tidak dapat
dihitung karena perlu dibulatkan. Mesin melaporkan aturan yang memakai `÷`
tanpa pembulatan di ujungnya, sebelum aturan dibekukan.

**Letak dan cara pembulatan adalah isi.** Membulatkan setiap baris lalu
menjumlah bisa berbeda dengan menjumlah lalu membulatkan. Keduanya sah, dan
pilihannya **wajib tertulis** di aturan. Cara membulatkan, misalnya setengah
menjauhi nol atau ke genap, juga isi. Ia ditulis di pustaka hitung, dari
`kelipatan_bawah`.

**Membagi tanpa sisa yang hilang.** Membagi 10.000.000 ke tiga bagian dengan
membulatkan setiap bagian bisa menghasilkan jumlah 9.999.999. Cara membagi
yang jumlahnya tepat sama dengan total, beserta penerima sisanya, juga isi.

Pustaka hitung pertama menyediakan `bagi_habis`: bagian dibulatkan ke bawah,
lalu sisanya diberikan ke anggota dengan pecahan terbesar, ke anggota pertama,
atau ke anggota terakhir. Sewa gedung 10.000.000 dibagi menurut luas 120, 80,
dan 100 m² menjadi 4.000.000, 2.666.667, dan 3.333.333. Jumlahnya tepat
10.000.000.

**Satuan ikut dihitung.**

| Operasi | Syarat dan hasil satuan |
|---|---|
| `+`, `−`, perbandingan | Kedua sisi wajib bersatuan sama. 1 kg + 500 g tidak dapat dihitung, kecuali diubah dulu |
| `×`, `÷` | Satuan digabung: cm × cm × cm = cm³; cm³ ÷ (cm³/kg) = kg |
| Hasil sifat hitungan | Satuannya wajib sesuai besaran di kartu sifatnya |

Tarif harian, misalnya, bersatuan IDR/hari, sehingga tarif × `lama(masa,
hari)` bersatuan IDR. Bila yang dibutuhkan bilangan murni, lamanya dibagi
dengan satuannya: `lama(masa, hari) ÷ 1 hari` = 3.

Satuan yang sama saling meniadakan: IDR/hari × hari = IDR. Satuan yang
berbeda **tidak** saling meniadakan, walaupun besarannya sama. IDR/hari × jam
bersatuan IDR·jam/hari, bukan IDR. Satuan seperti itu tidak punya besaran,
jadi tidak sesuai dengan kartu sifat yang besarannya uang, dan aturannya
salah tulis (HITUNG-24). Penulis aturan menyatakan lamanya dalam hari.

Nol tanpa satuan, baik dari kumpulan kosong maupun yang ditulis langsung
seperti `selain itu 0`, mengikuti satuan angka lain yang dipakai bersamanya.
Bila nol tanpa satuan menjadi hasil akhir sifat hitungan yang berbesaran,
satuannya tidak bisa ditentukan, sehingga hasilnya tidak dapat dihitung
karena satuan tidak cocok. Contohnya `jumlah` atas kumpulan kosong untuk total
dalam uang. Penulis aturan menulis `0 IDR` bila kumpulannya bisa kosong, dan
mesin melaporkan aturan seperti itu sebelum dibekukan.

### 2.9 Kosong dan tidak dapat dihitung

Setiap ungkapan menghasilkan salah satu dari tiga hal:

| Hasil | Artinya |
|---|---|
| **Nilai** | Hasil biasa |
| **Kosong** | Tidak ada nilai: sifat yang satu nilainya tanpa fakta pada *T*, rujukan yang kosong, atau dua rentang yang tidak beririsan |
| **Tidak dapat dihitung** | Hasilnya tidak bisa ditentukan, beserta alasannya |

**Kosong** boleh dibaca dan diperiksa dengan `ada(u)`. Kosong yang dipakai
untuk menghitung, misalnya dijumlahkan atau dibandingkan, menjadi tidak dapat
dihitung. Sifat hitungan yang hasilnya kosong dibaca seperti sifat tanpa
fakta.

Sifat yang banyak nilainya, baik dicatat maupun hitungan, menghasilkan
kumpulan nilai dari jenis nilainya. Tanpa nilai, hasilnya kumpulan tanpa
anggota, **bukan** kosong. Karena itu `ada(x.telepon)` selalu ya; yang dipakai
untuk memeriksa adalah `banyaknya(x.telepon) > 0`. Sifat hitungan untuk hal
yang pada *T* tidak tergolong ke konsepnya tetap kosong (§2.7, HITUNG-54).

**Tidak dapat dihitung** tidak pernah diam-diam menjadi 0 atau kosong. Ia
membawa **macam alasan** dari daftar tertutup, keterangan dalam bahasa
manusia, dan letaknya: aturan, hal, dan *T*.

| Macam alasan | Contoh |
|---|---|
| **nilai kosong** | Harga barang dipakai, tetapi barangnya belum punya harga |
| **bagi nol** | Harga per unit, untuk jumlah unit nol |
| **bukan satu** | `satu` menemukan dua kurs, atau tidak menemukan kurs sama sekali |
| **kumpulan kosong** | `terkecil` atau `terbesar` atas kumpulan kosong |
| **satuan tidak cocok** | 10 USD + 5.000 IDR; saat digeser 1 bulan |
| **perlu dibulatkan** | Hasil akhir berupa pecahan tak berujung |
| **melanggar arah** | Hasil negatif untuk sifat yang arahnya tanpa arah ([`03-nilai.md`](03-nilai.md), NILAI-18) |
| **putaran** | Rekursi kembali ke hal yang sama |
| **waktu terbalik** | `rentang(a, b)` dengan `b` sebelum `a` |
| **urutan tidak tentu** | `lipat` atas kelompok-kelompok yang sama menurut `urut` (§2.6) |
| **dihitamkan** **[sementara]** | Nilai yang dipakai sudah dihitamkan ([`01-fakta.md`](01-fakta.md) §2.6) |
| **dinyatakan aturan** | Aturan sendiri memakai `tidak_dapat_dihitung`, misalnya "stok tidak cukup". Termasuk bantu di pustaka hitung, misalnya "median atas kumpulan kosong" |

**Menular.** Bila sebagian ungkapan tidak dapat dihitung, seluruh hasilnya
tidak dapat dihitung, dengan alasan bagian itu. Yang tidak dihitung tidak ikut
menularkan: cabang `jika` yang tidak terpilih, sisi kanan `dan` atau `atau`
yang tidak perlu, `misalkan` yang namanya tidak dipakai, dan argumen bantu
yang tidak dipakai di dalam bantu itu.

**Alasan bagian pertama.** Bila beberapa bagian tidak dapat dihitung dengan
alasan berbeda, yang dilaporkan adalah alasan bagian pertama menurut urutan
hitung: urutan tulisan dari kiri, dan anggota kumpulan menurut urutannya,
atau menurut pemecah seri bila kumpulan itu tidak berurutan (§2.6). Kumpulan
yang tidak berurutan dan anggotanya bukan hal, misalnya hasil `sumbangan`,
tidak punya urutan hitung. Semua anggotanya dihitung, dan bila beberapa tidak
dapat dihitung, yang dilaporkan adalah macam alasan yang paling atas di tabel
di atas. Dengan begitu dua implementasi melaporkan alasan yang sama.

Contoh: pendapatan September dalam rupiah tidak dapat dihitung, macam alasan
"bukan satu", keterangan "kurs USD ke IDR pada 30 September belum ada".

### 2.10 Arah dalam hitungan

Setiap angka membawa arah dari kartu sifatnya ([`03-nilai.md`](03-nilai.md)
§2.3). Mesin memakainya untuk menangkap kesalahan tanda sebelum aturan
dibekukan:

| Mesin melaporkan | Contoh |
|---|---|
| Angka berarah **bertambah** dan **berkurang** dijumlahkan dengan `+` | `jumlah penerimaan + jumlah pengeluaran` untuk saldo |
| Angka **tanpa arah** dijumlahkan atau dikurangkan tanpa memilih menurut sifat yang menyatakan arahnya | `jumlah(semua(Mutasi), m: m.jumlah)`, padahal mutasi ada yang masuk dan ada yang keluar |

Laporan arah adalah **peringatan**: aturan yang benar tetapi tidak biasa tetap
boleh dibekukan, dengan alasan yang ditulis pemiliknya. Selain peringatan itu,
hasil negatif untuk sifat hitungan yang arahnya tanpa arah selalu tidak dapat
dihitung.

### 2.11 Hitungan terbuka dan sumbangan

Pemilik sebuah sifat hitungan menyatakan hitungannya **terbuka** atau
**tertutup**, seperti daftar pilihan ([`03-nilai.md`](03-nilai.md) §2.6):

| Hitungan | Artinya |
|---|---|
| **Tertutup** | Hanya aturan pemiliknya yang menentukan hasil |
| **Terbuka** | Siapa pun boleh menambah **sumbangan** di modulnya sendiri |

Contoh: kamus punya `Barang.tersedia`, terbuka. Modul pembelian menyumbang
barang yang diterima, modul penjualan menyumbang barang yang dijual, dan modul
penyewaan milik Rudi menyumbang barang yang sedang disewa:

```
hitungan uniti/barang/Barang.tersedia : angka (posisi), terbuka:
  jumlah(sumbangan)

sumbangan rudi/penyewaan/sedang_disewa ke Barang.tersedia:
  − jumlah(semua(Sewa, s: s.barang = ini dan T dalam s.masa), s: s.jumlah)
```

- Aturan pemilik membaca sumbangan dengan operasi `sumbangan`, dan menyatakan
  cara sumbangan digabung. Cara gabungnya wajib
  tidak bergantung pada urutan: `jumlah`, `terkecil`, `terbesar`,
  `semua_benar`, atau `ada_yang`. Pemilik boleh juga menulis bagiannya
  sendiri di luar sumbangan.
- Setiap sumbangan wajib menghasilkan jenis nilai, besaran, dan arah yang sama
  dengan hitungannya.
- Sumbangan hanya berlaku bagi organisasi yang memasang modul penyumbangnya.
  Organisasi yang tidak memasang modul Rudi mendapat stok tanpa potongan sewa.
- Hitungan yang tertutup boleh dibuka di versi berikutnya. Hitungan yang
  terbuka tidak boleh ditutup, karena sumbangan yang sudah ada akan kehilangan
  tempatnya ([`04-konsep.md`](04-konsep.md) §2.9).

Sumbangan tidak bisa mencegah satu kejadian yang dicatat dua kali di dua modul
berbeda: kejadian itu tetap terhitung dua kali. Itu masalah data, bukan bentuk.

### 2.12 Syarat

**Syarat** adalah aturan ya/tidak yang ditulis untuk sebuah konsep, misalnya
"stok tidak boleh negatif", "barang yang sedang disewa tidak bisa disewakan
lagi", atau "pembelian di atas 10 juta perlu disetujui manajer". Syarat
memakai kartu:

| Bagian kartu | Artinya | Wajib? |
|---|---|---|
| **Alamat**, **label**, **arti** | Seperti kartu sifat | wajib |
| **Berlaku untuk** | Satu konsep, beserta turunannya | wajib |
| **Aturan** | Ungkapan ya/tidak | wajib |
| **Pesan penolakan** | Kalimat untuk manusia bila syarat tidak terpenuhi | wajib |

Syarat ditulis di modul dan berlaku bagi organisasi yang memasang modul itu.
Siapa pun boleh menulis syarat untuk konsep milik siapa pun.

**Diperiksa per aksi.** Seperti sifat wajib ([`04-konsep.md`](04-konsep.md)
§2.7), syarat diperiksa setelah semua fakta dalam sebuah aksi
diperhitungkan:

1. Syarat yang membaca aksi (lihat *Membaca aksi* di bawah) dibaca untuk
   setiap hal yang disentuh langsung oleh aksi, pada setiap waktu yang
   disentuh aksi itu ([`04-konsep.md`](04-konsep.md) §2.7): waktu berlaku
   fakta-faktanya, ditambah waktu berlaku sasaran setiap koreksi, penarikan,
   dan penghitaman.
2. Syarat lain dibaca untuk setiap hal dari konsepnya, pada setiap waktu yang
   disentuh aksi itu dan pada setiap waktu berlaku fakta yang lebih
   kemudian. Dengan begitu koreksi mundur juga diperiksa pada kejadian
   sesudahnya, misalnya penjualan yang membuat stok negatif karena
   penerimaan sebelumnya dikoreksi.
3. Aksi **ditolak seluruhnya** bila ada syarat yang sesudah aksi bernilai
   tidak, padahal sebelum aksi bernilai ya atau belum ada. Syarat yang
   membaca aksi tidak punya nilai sebelum aksi, jadi dianggap belum ada.
4. Syarat yang sudah bernilai tidak sebelum aksi, misalnya karena syarat itu
   baru dipasang, tidak menghalangi aksi. Pelanggaran lama itu dilaporkan
   tersendiri.
5. Syarat yang tidak dapat dihitung diperlakukan sebagai tidak terpenuhi,
   dengan alasannya. Syarat yang hasilnya kosong diperlakukan sama, dengan
   macam alasan nilai kosong.

Pada setiap waktu itu, syarat hanya dibaca untuk hal yang pada waktu itu
tergolong ke konsepnya, seperti sifat hitungan (HITUNG-54).

Hal dan waktu yang hasilnya sama sebelum dan sesudah aksi tidak pernah
menolak, jadi implementasi boleh melewatinya bila bisa membuktikan hasilnya
sama ([`keputusan/0047`](../keputusan/0047-syarat-dan-perubahan-mundur.md)).

Di antara waktu-waktu itu syarat tidak dibaca. Syarat untuk masa depan, misalnya stok untuk sewa yang baru dimulai minggu
depan, ditulis dengan memeriksa setiap hari dalam rentangnya:

```
syarat Sewa.barang_cukup:
  semua_benar(deret(ini.masa, langkah: 1 hari),
              h: pada(h, ini.barang.tersedia) ≥ 0)
```

**Membaca aksi.** Hanya syarat yang boleh memakai `sebelum(…)`,
`aksi_ini.pelaku`, dan `aksi_ini.penyetuju`. Dengan itu, perpindahan status
dan izin cukup ditulis sebagai syarat. Syarat seperti ini adalah tentang aksi
itu sendiri, sehingga hanya dibaca untuk hal yang disentuh aksi (langkah 1):

```
syarat Pembelian.disetujui_bila_besar:
  ini.total ≤ 10.000.000 IDR
  atau (ada(aksi_ini.penyetuju)
        dan aksi_ini.penyetuju ≠ aksi_ini.pelaku
        dan ada_yang(semua(Kontrak, k: k.karyawan = aksi_ini.penyetuju),
                     k: k.jabatan = manajer))
```

**Penolakan.** Setiap penolakan menyebut:

| Bagian | Contoh |
|---|---|
| Syarat yang gagal, dengan alamatnya | `rudi/penyewaan/barang_cukup` |
| Modul asalnya, dengan versi persis | `rudi/penyewaan@v3` |
| Hal dan waktu berlaku tempat syarat gagal | sewa R2, 15 Oktober |
| Pesan penolakan, dan alasan bila syarat tidak dapat dihitung | "Stok barang ini tidak cukup pada sebagian masa sewa." |

Dengan begitu pihak yang ditolak tahu persis kenapa, dan modul siapa yang
menolaknya.

### 2.13 Catatan penolakan

Setiap aksi yang ditolak, oleh syarat maupun oleh aturan bentuk seperti sifat
wajib, dicatat sebagai **catatan penolakan**:

- aksi yang dicoba, beserta fakta-faktanya;
- pelaku dan penyetujunya, dan kapan dicoba;
- setiap penolakan, dengan bagian-bagian di §2.12.

Catatan penolakan **bukan fakta**. Ia tidak pernah ikut terbaca ketika fakta
dibaca, dan tidak pernah memengaruhi hasil hitungan. Ia bisa dibaca kembali:
untuk pemeriksaan, untuk pemilik usaha yang ingin tahu kenapa transaksinya
ditolak, dan untuk AI yang belajar dari kesalahannya.

### 2.14 Hasil hitungan

Setiap hasil hitungan menyebut dari mana ia datang
([`keputusan/0008`](../keputusan/0008-hasil-hitungan.md)):

| Bagian | Artinya |
|---|---|
| **Sifat hitungan** dan **hal** | Apa yang dihitung, untuk hal yang mana |
| **Parameter** | Bila ada |
| ***T*** dan ***D*** | Pada dua waktu mana ia dihitung |
| **Susunan modul** | Versi persis modul aturan itu, modul yang dipakainya, dan modul penyumbang yang dipasang |
| **Hasil** | Nilai, kosong, atau tidak dapat dihitung beserta alasannya |
| **Jejak** | Fakta-fakta yang membentuknya. Tidak harus disimpan, tetapi wajib bisa ditunjukkan bila diminta |

Dari fakta, susunan modul, parameter, *T*, dan *D* yang sama, hasilnya selalu
sama. Implementasi boleh menghitung dengan cara apa pun, misalnya hanya pada
hari-hari ketika saldo berubah, selama hasilnya sama persis.

### 2.15 Proyeksi

**Proyeksi** adalah hasil hitungan yang disimpan untuk mempercepat pembacaan.
Selain bagian di §2.14, proyeksi menyebut **fakta terakhir** yang sudah
diperhitungkan.

- Proyeksi boleh dibuang dan dibangun ulang kapan saja.
- Bila proyeksi berbeda dengan hitungan ulang dari fakta, yang benar adalah
  **hitungan dari fakta**.
- Pembaca harus bisa tahu apakah hasil yang dilihatnya mutakhir, misalnya
  "dihitung per 09.15; ada 3 fakta baru sejak itu".
- Cara menyimpan dan kapan memperbarui diserahkan ke implementasi.

Proyeksi untuk *D* yang sudah lewat tidak pernah usang, karena fakta yang
diketahui per *D* itu tidak akan berubah lagi. Yang perlu diperbarui hanya
proyeksi untuk keadaan terkini. Pengecualiannya penghitaman **[sementara]**:
proyeksi yang memakai nilai yang kemudian dihitamkan wajib dibuang.

### 2.16 Hasil yang dilaporkan ke luar

Laporan pajak Oktober dikirim dengan angka 12.000.000. Kemudian ada koreksi
fakta, dan hitungan ulangnya menjadi 12.500.000. Angka yang sudah dikirim tetap
harus diingat.

Hasil hitungannya tetap bukan fakta. Yang dicatat sebagai fakta adalah
**tindakan melaporkannya**, dengan **laporan itu sebagai subjeknya**:

| Subjek | Sifat | Nilai |
|---|---|---|
| laporan L-10 | angka yang dilaporkan | 12.000.000 IDR |
| laporan L-10 | dikirim | 15 November, pukul 10.00 WIB |
| laporan L-10 | dihitung dari | sifat `pajak_bulanan`, periode Oktober, *T* 31 Oktober, *D* 15 November |

Fakta ini tentang laporannya, bukan tentang pajaknya. Selisih antara yang
dilaporkan dan hitungan terkini selalu bisa ditemukan. Sifat untuk laporan
seperti ini adalah isi, dan disediakan di kamus.

### 2.17 Yang tidak bisa dilakukan aturan hitung

Aturan hitung **tidak bisa**:

- mencatat, mengubah, atau menarik fakta;
- membaca "sekarang", angka acak, atau apa pun dari luar fakta dan aturan;
- membaca fakta per *D* yang lain;
- memakai isi dari modul yang tidak disebutnya dengan versi persis.

Karena itu setiap aturan bisa diperiksa, dibandingkan antarversi, dan
dijalankan ulang oleh siapa pun.

## 3. Aturan

**Golongan**

- **HITUNG-1.** Aturan hitung WAJIB hanya menghasilkan turunan. Penetapan dan
  perkiraan WAJIB dicatat sebagai fakta lewat aksi.
- **HITUNG-2.** Aksi yang mencatat perkiraan SEBAIKNYA menyebut tingkat
  keyakinan.

**Macam aturan**

- **HITUNG-3.** Setiap aturan hitung WAJIB berupa sifat hitungan, bantu,
  syarat, atau sumbangan, dan WAJIB memiliki alamat.
- **HITUNG-4.** Sifat hitungan WAJIB memiliki kartu sifat, tepat satu aturan,
  dan pernyataan terbuka atau tertutup. Sifat hitungan WAJIB berlaku untuk
  tepat satu konsep.
- **HITUNG-5.** Nilai sifat hitungan TIDAK BOLEH dinyatakan sebagai fakta.
- **HITUNG-6.** Sifat hitungan WAJIB bisa dibaca dengan cara yang sama seperti
  sifat yang dicatat, pada (*T*, *D*).
- **HITUNG-7.** Bantu TIDAK BOLEH dibaca sebagai sifat. Bantu hanya BOLEH
  dipakai oleh aturan.
- **HITUNG-8.** Nilai sifat hitungan WAJIB berupa salah satu dari tujuh jenis
  nilai, sesuai kartu sifatnya. Nilai antara TIDAK BOLEH menjadi nilai sifat
  hitungan. Sifat hitungan yang banyak nilainya WAJIB menghasilkan kumpulan
  nilai dari jenis itu, dan tanpa nilai WAJIB menghasilkan kumpulan tanpa
  anggota, bukan kosong, kecuali untuk hal yang tidak tergolong ke konsepnya
  (HITUNG-54).

**Operasi dan tingkat**

- **HITUNG-9.** Aturan WAJIB hanya memakai operasi inti di §2.5 dan aturan
  hitung lain, termasuk bantu di pustaka hitung.
- **HITUNG-10.** Inti hitung TIDAK BOLEH ditambah oleh isi. Isi menambah cara
  hitung lewat pustaka hitung.
- **HITUNG-11.** Tingkat sebuah aturan WAJIB dihitung mesin dari operasi yang
  dipakainya, termasuk operasi di aturan lain yang dibacanya.
- **HITUNG-12.** Aturan yang memakai dirinya sendiri, langsung atau lewat
  aturan lain, WAJIB melakukannya hanya untuk hal lain, pada *T* dan *D* yang
  sama, dengan parameter yang sama. Bantu tanpa konsep TIDAK BOLEH memakai
  dirinya sendiri.
- **HITUNG-13.** Rekursi yang kembali ke hal yang sama sebelum selesai WAJIB
  menghasilkan tidak dapat dihitung karena putaran, beserta rantainya.

**Kepastian**

- **HITUNG-14.** Dari fakta, susunan modul, parameter, *T*, dan *D* yang sama,
  hasil sebuah aturan WAJIB selalu sama.
- **HITUNG-15.** Aturan TIDAK BOLEH membaca waktu selain *T*, waktu yang
  diturunkan dari *T* atau dari fakta, dan waktu yang ditulis di aturan.
- **HITUNG-16.** Aturan TIDAK BOLEH membaca fakta per *D* yang lain, dan TIDAK
  BOLEH mencatat atau mengubah fakta.
- **HITUNG-17.** Aturan WAJIB hanya memakai isi dari modulnya sendiri dan dari
  modul yang dipakainya dengan versi persis.
- **HITUNG-18.** `lipat` atas kumpulan yang tidak berurutan WAJIB menyebut
  `urut`. Kunci `urut` yang berupa hal WAJIB diurutkan dengan pemecah seri di
  §2.6, begitu juga anggota yang sama menurut `urut`. Bila anggota yang sama
  itu bukan hal dan tidak sama persis, hasilnya WAJIB tidak dapat dihitung
  karena urutan tidak tentu.
- **HITUNG-19.** Implementasi BOLEH menghitung dengan cara apa pun, selama
  hasilnya sama persis dengan hasil menurut dokumen ini.

**Angka dan satuan**

- **HITUNG-20.** Di dalam aturan, angka WAJIB dihitung sebagai pecahan pasti.
- **HITUNG-21.** Nilai sifat hitungan berupa angka WAJIB bisa ditulis sebagai
  desimal yang berujung. Bila tidak, hasilnya WAJIB tidak dapat dihitung
  karena perlu dibulatkan.
- **HITUNG-22.** *Dicabut
  ([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)). Cara
  membulatkan kini isi pustaka hitung.*
- **HITUNG-23.** *Dicabut
  ([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)). Membagi
  tanpa sisa kini isi pustaka hitung.*
- **HITUNG-24.** Penjumlahan, pengurangan, dan perbandingan WAJIB hanya untuk
  angka yang satuannya sama. Satuan hasil sifat hitungan WAJIB sesuai besaran
  di kartu sifatnya. Satuan yang berbeda TIDAK BOLEH dianggap saling
  meniadakan, walaupun besarannya sama.
- **HITUNG-25.** Kurs uang WAJIB diambil dari fakta.
- **HITUNG-50.** *Dicabut
  ([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)).
  `persentil` kini isi pustaka hitung.*
- **HITUNG-55.** Bila hasil sifat hitungan yang berbesaran adalah nol tanpa
  satuan, hasilnya WAJIB tidak dapat dihitung karena satuan tidak cocok. Mesin
  SEBAIKNYA melaporkan aturan yang bisa menghasilkan nol tanpa satuan sebelum
  aturan dibekukan.
- **HITUNG-56.** `kelipatan_bawah(n, ke: k)` WAJIB menghasilkan kelipatan `k`
  terbesar yang tidak lebih dari `n`. `k` WAJIB lebih dari nol. Bila satuan
  `n` dan `k` berbeda, hasilnya WAJIB tidak dapat dihitung karena satuan
  tidak cocok.

**Waktu**

- **HITUNG-26.** Rentang WAJIB dibaca setengah terbuka: dari awalnya sampai
  sebelum akhirnya.
- **HITUNG-27.** Fakta tentang sebuah kejadian SEBAIKNYA berlaku sejak
  kejadiannya.
- **HITUNG-53.** Bulan dan tahun WAJIB hanya dipakai untuk menggeser tanggal
  dan untuk selisih dua tanggal. Tanggal WAJIB hanya digeser dengan hari utuh,
  minggu, bulan, atau tahun. Selain itu, hasilnya WAJIB tidak dapat dihitung
  karena satuan tidak cocok.
- **HITUNG-54.** Sifat hitungan yang ditanyakan untuk hal yang pada *T* tidak
  tergolong ke konsepnya WAJIB menghasilkan kosong.

**Kosong dan tidak dapat dihitung**

- **HITUNG-28.** Hasil yang tidak dapat dihitung WAJIB menyebut satu macam
  alasan dari §2.9, keterangan dalam bahasa manusia, dan letaknya.
- **HITUNG-29.** Hasil yang tidak dapat dihitung TIDAK BOLEH diganti menjadi
  0 atau kosong.
- **HITUNG-30.** Bila sebagian ungkapan yang dihitung tidak dapat dihitung,
  seluruh ungkapan WAJIB tidak dapat dihitung, dengan alasan bagian itu.
- **HITUNG-51.** `misalkan` WAJIB hanya dihitung bila namanya dipakai, dan
  argumen bantu WAJIB hanya dihitung bila dipakai di dalam bantu itu. Bagian
  yang tidak dihitung TIDAK BOLEH membuat hasil tidak dapat dihitung.
- **HITUNG-52.** Bila beberapa bagian tidak dapat dihitung, alasan yang
  dilaporkan WAJIB alasan bagian pertama menurut urutan hitung di §2.9. Untuk
  kumpulan yang tidak berurutan dan anggotanya bukan hal, yang dilaporkan
  WAJIB macam alasan yang paling atas di tabel §2.9.

**Arah**

- **HITUNG-31.** Mesin WAJIB melaporkan pencampuran arah menurut §2.10 sebelum
  aturan dibekukan. Aturan yang dilaporkan SEBAIKNYA diperbaiki, atau diberi
  alasan tertulis oleh pemiliknya.

**Terbuka dan sumbangan**

- **HITUNG-32.** Sumbangan TIDAK BOLEH ditambahkan ke hitungan yang tertutup.
- **HITUNG-33.** Sumbangan WAJIB menghasilkan jenis nilai, besaran, dan arah
  yang sama dengan hitungan yang disumbangnya.
- **HITUNG-34.** Cara menggabung sumbangan WAJIB salah satu dari: `jumlah`,
  `terkecil`, `terbesar`, `semua_benar`, `ada_yang`.
- **HITUNG-35.** Sumbangan WAJIB berlaku hanya bagi organisasi yang memasang
  modul penyumbangnya.
- **HITUNG-36.** Hitungan yang terbuka TIDAK BOLEH ditutup.
- **HITUNG-49.** `sumbangan` TIDAK BOLEH dipakai di luar aturan sifat hitungan
  yang terbuka.

**Syarat**

- **HITUNG-37.** Syarat WAJIB memiliki kartu dengan alamat, label, arti, satu
  konsep tempat ia berlaku, aturan ya/tidak, dan pesan penolakan.
- **HITUNG-38.** Syarat WAJIB diperiksa per aksi, untuk hal dan pada waktu
  di §2.12 langkah 1 dan 2. Aksi yang
  membuat sebuah syarat bernilai tidak, padahal sebelumnya bernilai ya atau
  belum ada, WAJIB ditolak seluruhnya.
- **HITUNG-39.** Syarat yang tidak dapat dihitung, atau yang hasilnya kosong,
  WAJIB diperlakukan sebagai tidak terpenuhi.
- **HITUNG-40.** `sebelum`, `aksi_ini.pelaku`, dan `aksi_ini.penyetuju` TIDAK
  BOLEH dipakai di luar syarat.
- **HITUNG-57.** Syarat yang memakai `sebelum` atau `aksi_ini` WAJIB dibaca
  hanya untuk hal yang disentuh aksi, pada waktu yang disentuh aksi, dan nilainya
  sebelum aksi WAJIB dianggap belum ada.
- **HITUNG-41.** Setiap penolakan WAJIB menyebut syarat dan alamatnya, modul
  asalnya dengan versi persis, hal dan waktu berlaku tempat syarat gagal, dan
  pesan penolakannya.

**Catatan penolakan**

- **HITUNG-42.** Setiap aksi yang ditolak WAJIB dicatat sebagai catatan
  penolakan dengan bagian-bagian di §2.13.
- **HITUNG-43.** Catatan penolakan TIDAK BOLEH dibaca sebagai fakta dan TIDAK
  BOLEH memengaruhi hasil hitungan.

**Hasil dan proyeksi**

- **HITUNG-44.** Setiap hasil hitungan WAJIB menyebut bagian-bagian di §2.14,
  dan jejaknya WAJIB bisa ditunjukkan bila diminta.
- **HITUNG-45.** Proyeksi WAJIB menyebut fakta terakhir yang sudah
  diperhitungkan. Proyeksi BOLEH dibuang dan dibangun ulang kapan saja.
- **HITUNG-46.** Bila proyeksi berbeda dengan hitungan ulang dari fakta, yang
  WAJIB dipakai adalah hitungan dari fakta.
- **HITUNG-47.** Pembaca proyeksi WAJIB bisa mengetahui *D*-nya, dan SEBAIKNYA
  diberi tahu bila ada fakta yang dicatat sesudahnya.

**Hasil yang dilaporkan**

- **HITUNG-48.** Hasil yang dilaporkan ke luar SEBAIKNYA dicatat sebagai fakta
  tentang laporannya, dengan menyebut sifat hitungan, parameter, *T*, dan *D*
  asalnya.

## 4. Contoh

Kasus lengkap, 38 kasus dari 12 domain, ada di uji kertas
[`uji/01-hitung.md`](../uji/01-hitung.md). Tiga di antaranya:

**Penyewaan: tarif berubah di tengah masa sewa.** Tarif tenda 50.000 sehari,
diganti 60.000 sejak 1 November. Sewa 29 Oktober sampai 3 November. Dua
kebijakan, keduanya bisa ditulis:

```
hitungan Sewa.total_bayar_a : angka (uang, bertambah), tertutup:
  pada(ini.masa, ini.barang.tarif_harian) × lama(ini.masa, hari)

hitungan Sewa.total_bayar_b : angka (uang, bertambah), tertutup:
  jumlah(riwayat(ini.barang.tarif_harian, dalam: ini.masa),
         r: r.nilai × lama(r.rentang, hari))
```

Kebijakan A, tarif pada hari mulai: 5 × 50.000 = **250.000**. Kebijakan B,
tarif yang berlaku setiap hari: 3 × 50.000 + 2 × 60.000 = **270.000**. Standar
tidak memilih kebijakannya; standar memastikan kebijakan mana pun tertulis
jelas.

**Klinik: tanggungan asuransi dengan plafon tahunan.** Tanggungan 80%, plafon
10.000.000 untuk satu masa polis selama setahun. Klaim dalam masa itu
5.000.000, 6.000.000, 3.000.000, dan 1.000.000, berurutan.

```
bantu Polis.pembayaran : kumpulan:
  lipat(semua(Klaim, k: k.polis = ini
                        dan k.tanggal dalam rentang(ini.mulai, ini.selesai)),
        urut: k: k.tanggal,
        awal: {sisa: ini.plafon, bayar: []},
        langkah: (a, k):
          misalkan b = terkecil(k.jumlah × 0,8, a.sisa)
          {sisa: a.sisa − b, bayar: tambah_akhir(a.bayar, {klaim: k, jumlah: b})}
  ).bayar

hitungan Klaim.dibayar : angka (uang, bertambah), tertutup:
  jumlah(ini.polis.pembayaran, b: jika b.klaim = ini maka b.jumlah selain itu 0)
```

Hasilnya 4.000.000; 4.800.000; **1.200.000**, karena plafonnya tinggal itu;
lalu **0**. Tingkat 2.

**Sekolah: peringkat kelas.** Nilai rata-rata Budi 88, Ani 84,9, Citra 84,9,
Dodi 70.

```
hitungan Siswa.peringkat : angka (posisi), tertutup:
  1 + banyaknya(semua(Siswa, s: s.kelas = ini.kelas
                               dan s.nilai_rata > ini.nilai_rata))
```

Budi **1**, Ani **2**, Citra **2**, Dodi **4**. Nilai yang sama mendapat
peringkat yang sama dengan sendirinya, tanpa operasi "urutkan".

## 5. Bukan contoh

- **`hari_ini()` di dalam aturan.** Waktu yang ditanyakan diberikan penanya
  sebagai *T*.
- **Aturan yang mencatat jurnal sebagai fakta.** Jurnal yang diturunkan dari
  faktur adalah hitungan. Bila hukum mewajibkan jurnal dicatat sebagai
  tindakan resmi, pencatatannya adalah aksi dengan pelaku mesin dan penyetuju.
- **Nomor faktur berikutnya sebagai sifat hitungan.** Itu penetapan, dicatat
  saat faktur dicatat.
- **Ramalan penjualan sebagai sifat hitungan.** Itu perkiraan, dicatat sebagai
  fakta dengan pelakunya.
- **Aturan yang mengambil kurs dari layanan di internet.** Kurs dicatat
  sebagai fakta, lalu dibaca.
- **Membagi 10.000.000 ke tiga bagian dengan membulatkan setiap bagian
  sendiri-sendiri.** Jumlahnya bisa 9.999.999. Yang dipakai cara membagi tanpa
  sisa yang hilang, misalnya `bagi_habis` di pustaka hitung.
- **Operasi baru di inti untuk satu cara hitung**, misalnya `bulatkan_genap`.
  Cara itu ditulis di pustaka hitung.
- **Kurs yang tidak ada dibaca sebagai 1**, atau harga yang kosong dibaca
  sebagai 0.
- **Sumbangan ke hitungan yang tertutup.**

## 6. Alasan

- **Tiga golongan angka.** Standar tidak perlu menjadi bahasa pemrograman
  lengkap untuk menampung semua kenyataan: yang dihitung cukup bagian yang
  pasti, dan sisanya dicatat sebagai fakta.
  ([`keputusan/0025`](../keputusan/0025-tiga-golongan-angka.md))
- **Operasi tertutup dan bertingkat.** Setiap aturan bisa diperiksa,
  dibandingkan, dan pasti selesai, dan implementasi bisa dibuat bertahap.
  ([`keputusan/0026`](../keputusan/0026-operasi-bertingkat.md))
- **Sifat hitungan dibaca seperti sifat**, sehingga manusia dan AI membaca
  data dan hasil hitungan dengan satu cara.
  ([`keputusan/0028`](../keputusan/0028-sifat-hitungan.md))
- **Dua waktu, tanpa "sekarang", rentang setengah terbuka**, supaya hasil
  bisa dibaca kembali seperti keadaannya pada hari mana pun.
  ([`keputusan/0029`](../keputusan/0029-waktu-dalam-hitungan.md))
- **Tidak dapat dihitung, bukan 0.** Angka yang salah tanpa terlihat lebih
  berbahaya daripada angka yang tidak ada.
  ([`keputusan/0030`](../keputusan/0030-tidak-dapat-dihitung.md))
- **Hitungan terbuka dan sumbangan**, supaya modul dari pembuat yang berbeda
  bisa menyusun satu angka tanpa saling mengubah.
  ([`keputusan/0031`](../keputusan/0031-hitungan-terbuka.md))
- **Proyeksi** dan **hasil yang dilaporkan**: hasil boleh disimpan dan
  diingat, tanpa pernah menjadi kebenaran kedua.
  ([`keputusan/0032`](../keputusan/0032-proyeksi.md),
  [`keputusan/0033`](../keputusan/0033-hasil-yang-dilaporkan.md))
- **Syarat per aksi, dan catatan penolakan.** Aturan bisnis ditulis dengan
  balok yang sama, dan setiap penolakan bisa dijelaskan.
  ([`keputusan/0034`](../keputusan/0034-syarat.md),
  [`keputusan/0035`](../keputusan/0035-catatan-penolakan.md))
- **Pecahan pasti, pembulatan tertulis, satuan ikut dihitung**, supaya dua
  implementasi memberi angka yang sama sampai rupiah terakhir.
  ([`keputusan/0041`](../keputusan/0041-angka-dalam-hitungan.md))
- **Arah diperiksa mesin.** ([`keputusan/0027`](../keputusan/0027-arah-angka.md))
- **Celah yang ditemukan mesin ditutup dengan arti yang paling mudah ditebak
  orang**, lalu dibuktikan dengan penghitung acuan sebelum ditetapkan.
  ([`keputusan/0044`](../keputusan/0044-pelengkap-dari-penghitung-acuan.md))
- **Inti kecil, cara hitung sebagai isi.** Bentuk tetap walaupun cara hitung
  terus bertambah. Cara baru ditulis di pustaka dan dibuktikan dengan contoh,
  tanpa mengubah bentuk. ([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Kumpulkan, ringkas, kelompokkan | SELECT, agregat, dan GROUP BY di SQL (ISO/IEC 9075) |
| Urut dan lipat | fungsi jendela di SQL:2003; *fold* di bahasa pemrograman fungsional |
| Rekursi terbatas | WITH RECURSIVE di SQL:1999; Datalog |
| Pembaruan proyeksi | ringkasan distributif, aljabar, dan holistik (Gray dkk., *Data Cube*, 1997); *incremental view maintenance*; *differential dataflow* |
| Pembacaan pada dua waktu | tabel bitemporal di SQL:2011; XTDB, Datomic |
| Angka pasti | `xsd:decimal`; bilangan rasional pasti |
| Satuan ikut dihitung | aljabar satuan di UCUM dan QUDT |
| Inti dan pustaka hitung | fungsi bawaan dan pustaka baku (*standard library*) di bahasa pemrograman |
| Bagi habis dengan sisa terbesar, di pustaka hitung | metode sisa terbesar (Hamilton) |
| Rentang setengah terbuka | kebiasaan rentang [mulai, selesai) di SQL:2011 dan di banyak pustaka waktu |
| Syarat | SHACL (W3C); *assertion* di XBRL Formula |
| Notasi aturan | FEEL di DMN (OMG); CEL. Boleh dijembatani di lampiran |
| Proyeksi | *projection* dan *read model* di *event sourcing* |

## 8. Pertanyaan terbuka

1. **Tata tulis lengkap.** Dirinci di
   [`lampiran/A-tata-tulis.md`](../lampiran/A-tata-tulis.md), yang masih
   draf. Dokumen ini menjadi usulan bersama lampiran itu. Celah arti yang
   ditemukan saat menulis tata tulis sudah ditetapkan di sini
   ([`keputusan/0043`](../keputusan/0043-pelengkap-dari-tata-tulis.md)),
   begitu juga celah yang ditemukan penghitung acuan
   ([`keputusan/0044`](../keputusan/0044-pelengkap-dari-penghitung-acuan.md)).
   Celah yang tersisa dicatat di
   [`uji/acuan/README.md`](../uji/acuan/README.md).
2. **Riwayat sifat hitungan.** Apakah `riwayat` perlu bisa dipakai untuk sifat
   hitungan? Untuk aturan yang memakai `T`, nilainya bisa berubah setiap saat,
   sehingga riwayatnya tidak selalu bisa ditulis sebagai daftar.
3. **Cara hitung yang belum teruji.** Pembulatan ke genap (*banker's
   rounding*), konvensi hari seperti 30/360, dan pangkat pecahan ditulis di
   pustaka hitung bila ada kasus nyata. Urutan menurun dan saringan atas
   kumpulan antara mungkin perlu di inti; keduanya diuji dulu dengan ujian
   masuk inti (§2.5).
4. **Syarat dan perubahan mundur.** Terjawab: diuji penghitung acuan dan
   ditetapkan di [`keputusan/0047`](../keputusan/0047-syarat-dan-perubahan-mundur.md). Biaya untuk koreksi yang sangat jauh ke
   belakang termasuk pertanyaan 6.
5. **Aturan yang berbeda untuk konsep turunan.** Bolehkah konsep turunan
   memakai aturan sendiri untuk sifat hitungan milik induknya?
6. **Batas sumber daya.** Aturan yang pasti selesai bisa tetap sangat mahal,
   misalnya syarat harian untuk sewa seratus tahun. Apakah perlu batas baku
   yang sama di semua implementasi?
7. **Ketelitian setiap mata uang.** Apakah pembulatan uang boleh mengikuti
   ketelitian mata uangnya di ISO 4217 secara bawaan
   ([`03-nilai.md`](03-nilai.md) §8)?
8. **Susunan modul di masa lalu.** Hasil bergantung pada modul yang dipasang.
   Untuk membaca hasil per *D* yang sudah lewat, kapan sebuah modul dipasang
   perlu tercatat. Dibahas bersama kepemilikan, di v0.2 ([`keputusan/0048`](../keputusan/0048-kepemilikan-ke-v02.md)).
9. **Masa simpan catatan penolakan.** Catatan penolakan bisa memuat data
   pribadi dari aksi yang dicoba. Berapa lama disimpan, dan apakah bisa
   dihitamkan ([`kajian/01-ekosistem.md`](../kajian/01-ekosistem.md), D2)?
10. **Contoh untuk bantu tanpa konsep.** [`08-bukti.md`](08-bukti.md) hanya
    mengenal pertanyaan `hal.sifat`, sehingga bantu pustaka dicontohkan lewat
    konsep tumpuan. Perlu bentuk contoh yang memanggil bantu langsung.
11. **Jenis parameter dan hasil bantu.** Bantu belum bisa menyatakan jenis
    parameternya, atau hasil "angka atau tanggal". Akibatnya `persentil` di
    pustaka hanya untuk angka.
12. **Pengikat dan argumen bernama untuk bantu,** supaya `median(k, x: x.lama)`
    dan `bulatkan(n, ke: 1, cara: biasa)` bisa ditulis seperti operasi inti
    ([`lampiran/A-tata-tulis.md`](../lampiran/A-tata-tulis.md) §2.7).
13. **Bulan kalender.** 31 Januari + 1 bulan adalah konvensi, dan sebagian
    domain memakai konvensi lain. Apakah geser dan selisih dalam bulan tetap
    di inti, atau sebagian pindah ke pustaka?
