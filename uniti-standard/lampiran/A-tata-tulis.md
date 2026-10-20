# Lampiran A. Tata tulis

Status: draf

## 1. Tujuan

Dokumen bentuk menetapkan **apa** artinya sebuah aturan, sebuah contoh, atau
sebuah kartu. Lampiran ini menetapkan **cara menulisnya** dalam **notasi
acuan**, supaya tulisan yang sama dibaca sama persis oleh setiap orang dan
setiap mesin. Ia menjawab pertanyaan terbuka tentang tata tulis di
[`06-aturan-hitung.md`](../bentuk/06-aturan-hitung.md) §8 dan
[`08-bukti.md`](../bentuk/08-bukti.md) §8.

## 2. Definisi

### 2.1 Kedudukan lampiran ini

**Notasi acuan** adalah cara menulis yang dipakai di dokumen standar, di
contoh, dan di uji kesesuaian.

- Yang distandarkan tetap **bentuk dan artinya**, di dokumen `bentuk/`.
  Lampiran ini tidak menambah arti baru. Bila lampiran ini dan dokumen bentuk
  berbeda, yang benar adalah dokumen bentuk.
- Implementasi boleh menyimpan isi dalam format lain, misalnya JSON atau RDF,
  bila artinya sama persis dengan tulisan dalam notasi acuan
  ([`06-aturan-hitung.md`](../bentuk/06-aturan-hitung.md) §2.4).
- Uji kesesuaian ditulis dalam notasi acuan. Implementasi yang ingin
  menjalankannya membaca notasi ini sendiri atau lewat penerjemah. Caranya
  bebas; artinya wajib sama.

### 2.2 Huruf, baris, dan catatan

**Huruf.** Tulisan memakai UTF-8. Lambang hitung ditulis dengan lambang
matematika:

| Lambang | Arti | Bukan |
|---|---|---|
| `×` | kali | `*`, `x` |
| `÷` | bagi | `/`, `:` |
| `−` | kurang, dan tanda negatif | `-` (tanda hubung) |
| `≠` `≤` `≥` | tidak sama, paling besar, paling kecil | `!=`, `<=`, `>=` |
| `+` `=` `<` `>` | tambah, sama, kurang dari, lebih dari | |

Tanda hubung `-` hanya dipakai di dalam nama pemilik dan modul, misalnya
`kemah-ceria`. Garis miring `/` hanya dipakai di dalam alamat dan di dalam
satuan, misalnya `IDR/hari`.

**Baris.** Tulisan terdiri dari **bagian**: modul, kartu, aturan, atau
contoh. Setiap bagian dimulai dengan kata kunci di awal baris, tanpa spasi di
depannya. Isinya ditulis di baris-baris berikutnya yang menjorok ke dalam
dengan spasi. Tab tidak dipakai.

**Catatan.** Tanda `#` memulai catatan untuk manusia sampai akhir baris,
kecuali di dalam teks bertanda petik. Mesin tidak membaca catatan.

### 2.3 Nilai tetap

Nilai yang ditulis langsung, di aturan maupun di contoh:

| Nilai | Cara menulis | Contoh |
|---|---|---|
| **Angka** | Koma untuk desimal. Titik untuk pemisah ribuan, boleh dipakai dan boleh tidak; bila dipakai, setiap tiga angka | `150.000`, `150000`, `0,8`, `1.234,5` |
| **Angka negatif** | Tanda `−` di depan | `−5.000 IDR` |
| **Persen** | `%` sesudah angka. Artinya angka itu dibagi 100, tanpa satuan | `5%` sama dengan `0,05` |
| **Angka bersatuan** | Angka, satu spasi, lalu satuan (§2.4) | `150.000 IDR`, `2,5 kg`, `3 hari`, `50.000 IDR/hari` |
| **Teks** | Diapit tanda petik dua. Tanda petik di dalam teks ditulis dua kali. Kode bahasa boleh ditulis sesudahnya | `"Tenda besar"`, `"Tenda ""dome"""`, `"Tent"@en` |
| **Ya/tidak** | `ya` atau `tidak` | `ya` |
| **Tanggal** | Tanggal, nama bulan, tahun empat angka. Tahun selalu ditulis | `6 Okt 2026`, `6 Oktober 2026` |
| **Saat** | Tanggal, jam dengan titik, dan zona waktu | `6 Okt 2026 09.00 WIB`, `6 Okt 2026 09.00.30 UTC+7` |
| **Pilihan** | Nama pilihan (§2.5) | `manajer`, `lunas` |
| **Lama** | Angka bersatuan lama waktu | `1 bulan`, `36 bulan`, `90 menit` |

**Nama bulan.** Januari, Februari, Maret, April, Mei, Juni, Juli, Agustus,
September, Oktober, November, Desember. Boleh disingkat menjadi tiga huruf:
Jan, Feb, Mar, Apr, Mei, Jun, Jul, Agu, Sep, Okt, Nov, Des.

**Koma desimal dan koma pemisah.** Koma di antara dua angka tanpa spasi adalah
koma desimal. Koma pemisah argumen selalu diikuti spasi: `terkecil(1, 5)`
adalah dua argumen, sedangkan `terkecil(1,5)` adalah satu angka.

**Rujukan** tidak punya nilai tetap di aturan, karena identitas sebuah hal
tidak bermakna. Di contoh, rujukan ditulis dengan nama setempat (§2.9).

### 2.4 Satuan, besaran, dan zona waktu **[sementara]**

> Daftar di bagian ini sementara. Daftar resminya adalah isi, di
> `isi/daftar-kode` ([`03-nilai.md`](../bentuk/03-nilai.md) §2.3), yang belum
> ditulis.

**Cara menulis satuan.** Sebuah satuan adalah satu kode, atau beberapa kode
yang dihubungkan dengan `/` (per) atau `·` (kali). Kode boleh diberi pangkat
`²` atau `³`. Contoh: `IDR`, `kg`, `m²`, `IDR/hari`, `cm³/kg`.

**Satuan sementara:**

| Besaran | Kode di notasi acuan | Padanan UCUM | Hubungan |
|---|---|---|---|
| `uang` | kode ISO 4217: `IDR`, `USD`, … | — | Tidak ada hubungan tetap; kurs dicatat sebagai fakta |
| `lama_waktu` | `detik`, `menit`, `jam`, `hari`, `minggu` | `s`, `min`, `h`, `d`, `wk` | 1 menit = 60 detik; 1 jam = 60 menit; 1 hari = 24 jam; 1 minggu = 7 hari |
| `lama_waktu` | `bulan`, `tahun` | `mo`, `a` | Bulan dan tahun kalender: 1 tahun = 12 bulan. Tidak punya hubungan tetap dengan hari |
| `massa` | `g`, `kg` | `g`, `kg` | 1 kg = 1.000 g |
| `panjang` | `mm`, `cm`, `m`, `km` | `mm`, `cm`, `m`, `km` | 10 mm = 1 cm; 100 cm = 1 m; 1.000 m = 1 km |

Besaran turunan ditulis dengan cara yang sama seperti satuannya:
`panjang²` untuk luas, `uang/lama_waktu` untuk tarif.

**Zona waktu sementara:** `WIB` (UTC+7), `WITA` (UTC+8), `WIT` (UTC+9),
`UTC`, atau selisih dari UTC dalam jam dan menit: `UTC+7`, `UTC+5.30`,
`UTC−3`.

### 2.5 Nama dan alamat

**Bentuk nama** mengikuti [`02-alamat.md`](../bentuk/02-alamat.md) §2.4:
konsep dan daftar pilihan diawali huruf besar (`Sewa`); sifat, pilihan,
aturan, contoh, parameter, dan nama antara memakai huruf kecil
(`tarif_harian`).

**Nama singkat dan alamat lengkap.** Sebuah isi boleh disebut dengan nama
singkatnya (`Sewa`) atau alamat lengkapnya (`rudi/penyewaan/Sewa`). Nama
singkat dicari di modul tempat tulisan itu berada, lalu di modul-modul yang
dipakainya. Bila nama singkat ditemukan di lebih dari satu modul, alamat
lengkap wajib dipakai. ‹akar› tidak ditulis.

**Nama sesudah titik.** Di `x.s`, nama `s` dibaca menurut nilai `x`:

| Bila `x` adalah | `s` adalah |
|---|---|
| Hal | Sifat, sifat hitungan, atau bantu yang berlaku untuk konsepnya. Boleh alamat lengkap: `ini.uniti/barang/nama` |
| Rekaman | Nama bagiannya |
| Rentang | `mulai` atau `selesai` ([`06-aturan-hitung.md`](../bentuk/06-aturan-hitung.md) §2.5) |

**Nama tanpa titik** di dalam ungkapan dicari berurutan:

1. **Nama antara**, yaitu nama yang hanya berlaku di dalam satu aturan:
   pengikat (§2.7), `misalkan`, atau parameter aturan.
2. **Pilihan** dari daftar pilihan yang terlihat dari modul ini.
3. **Satuan**, misalnya `IDR` di `k.ke = IDR`.

Nama antara tidak boleh sama dengan nama pilihan yang terlihat. Bila
sebuah pilihan dan sebuah satuan bernama sama, pilihannya wajib ditulis
dengan alamat lengkap.

**Kata kunci.** Kata-kata berikut punya arti tetap, dan tidak boleh dipakai
sebagai nama antara atau nama aturan:

- `ini`, `T`, `aksi_ini`, `sumbangan`, `ya`, `tidak`;
- `jika`, `maka`, `selain`, `itu`, `dan`, `atau`, `bukan`, `dalam`,
  `misalkan`, `dengan`;
- nama setiap operasi di
  [`06-aturan-hitung.md`](../bentuk/06-aturan-hitung.md) §2.5.

Kata kunci tetap boleh dipakai sebagai nama sifat, karena nama sifat selalu
ditulis sesudah titik: `p.jumlah` adalah sifat `jumlah`, bukan operasi
`jumlah`.

### 2.6 Ungkapan

**Urutan baca.** Bila tidak ada kurung, ungkapan dibaca menurut tabel ini,
dari yang paling erat:

| Urutan | Operasi | Dibaca |
|---|---|---|
| 1 | `x.s`, `x.s(…)`, panggilan `f(…)`, kurung `(…)` | dari kiri |
| 2 | `−` di depan (negatif) | |
| 3 | `×`, `÷` | dari kiri |
| 4 | `+`, `−` | dari kiri |
| 5 | `=`, `≠`, `<`, `≤`, `>`, `≥`, `dalam` | tidak berantai |
| 6 | `bukan` | |
| 7 | `dan` | dari kiri |
| 8 | `atau` | dari kiri |
| 9 | `r dengan a = u` | dari kiri |
| 10 | `jika … maka … selain itu …` | |

Jadi `a + b × c` sama dengan `a + (b × c)`, dan `bukan a = b` sama dengan
`bukan (a = b)`. Perbandingan tidak boleh berantai: `a < b < c` ditulis
`a < b dan b < c`.

**`jika`** selalu memakai `selain itu`. Bagian sesudah `selain itu` meluas
sejauh mungkin, sehingga `jika` di tengah ungkapan lain ditulis di dalam
kurung: `terbesar(0, (jika ada(b) maka b selain itu a) − c)`.

**`dengan`** membuat salinan rekaman dengan satu bagian diganti. Untuk
mengganti dua bagian, `dengan` ditulis dua kali:
`r dengan a = 1 dengan b = 2`.

**`misalkan`** selalu menempati barisnya sendiri. Ungkapannya berakhir di akhir
baris itu, kecuali masih ada kurung yang belum ditutup. Ungkapan sesudah
baris-baris `misalkan` adalah hasilnya:

```
misalkan pkp = ini.penghasilan_kena_pajak
misalkan batas = 60.000.000 IDR
terkecil(pkp, batas) × 5%
```

**Rekaman dan kumpulan.** Rekaman ditulis `{a: …, b: …}`. Kumpulan berurutan
ditulis `[…]`, dengan anggota dipisah koma; `[]` adalah kumpulan tanpa
anggota.

**Baris baru.** Di dalam sebuah ungkapan, pindah baris sama dengan spasi,
kecuali untuk `misalkan`. Ungkapan sebuah aturan berakhir sebelum baris
pertama yang tidak lebih menjorok daripada baris kepalanya (bentuk ringkas)
atau daripada kata `aturan:` (bentuk lengkap).

### 2.7 Panggilan dan pengikat

**Pengikat** memberi nama antara kepada setiap anggota kumpulan:
`s: s.jumlah` artinya "untuk setiap anggota, sebut saja `s`, hitung
`s.jumlah`". Pengikat dengan dua nama ditulis `(a, k): …`, dan hanya dipakai di
`langkah` milik `lipat`.

**Argumen bernama** ditulis `nama: nilai`, misalnya `ke: 1 IDR`. Karena inti hitung
tertutup, setiap operasi punya bentuk panggilan yang tetap. Dari
bentuk itu mesin tahu apakah `x:` adalah argumen bernama atau pengikat.
Argumen bernama ditulis sesudah argumen biasa, dengan urutan seperti di tabel.

| Operasi | Bentuk panggilan |
|---|---|
| `semua` | `semua(K)`, `semua(K, x: kondisi)` |
| `satu`, `banyaknya`, `ada`, `satuan`, `sebelum` | `satu(u)` |
| `tiap`, `gabung` | `tiap(k, x: u)` |
| `kelompokkan` | `kelompokkan(k, menurut: x: u)` |
| `jumlah` | `jumlah(k)`, `jumlah(k, x: u)` |
| `terkecil`, `terbesar` | `terkecil(k)`, `terkecil(k, x: u)`, `terkecil(a, b)` |
| `semua_benar`, `ada_yang` | `semua_benar(k, x: kondisi)` |
| `pangkat` | `pangkat(a, n)` |
| `kelipatan_bawah` | `kelipatan_bawah(n, ke: q)` |
| `rentang`, `irisan`, `pada`, `tambah_akhir` | Dua argumen biasa: `rentang(a, b)`, `pada(t, u)` |
| `selisih` | `selisih(a, b, satuan)` |
| `lama` | `lama(r, satuan)` |
| `deret` | `deret(r, langkah: lama)` |
| `riwayat` | `riwayat(x.s, dalam: r)` |
| `ubah` | `ubah(n, ke: satuan)` |
| `tidak_dapat_dihitung` | `tidak_dapat_dihitung(teks)` |
| `lipat` | `lipat(k, urut: x: u, awal: a, langkah: (s, x): u)`. `urut` boleh dihilangkan untuk kumpulan yang sudah berurutan |

Ringkasan tanpa pengikat, misalnya `jumlah(k)`, meringkas anggota kumpulannya
sendiri. Artinya sama dengan `jumlah(k, x: x)`.

**Tempat satuan.** Argumen ketiga `selisih`, argumen kedua `lama`, dan `ke:`
milik `ubah` selalu dibaca sebagai satuan, bukan sebagai nama antara. Jadi
`lama(bulan, hari)` dengan parameter bernama `bulan` tetap jelas: yang pertama
parameter, yang kedua satuan.

**Aturan lain.** Sifat hitungan dan bantu milik sebuah konsep dipanggil
seperti sifat: `ini.masa`, `ini.gaji(periode)`. Bantu tanpa konsep dipanggil
dengan namanya: `kalikan(daftar, 2)`. Argumen untuk aturan tidak pernah
bernama, dan tidak pernah berupa pengikat.

Bantu di pustaka hitung dipanggil dengan cara yang sama, misalnya
`median(tiap(k, x: x.lama))` dan `bulatkan(n, 1 IDR, biasa)`
([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)). Nama
pilihan seperti `biasa` dicari di modul yang dipakai, seperti nama pilihan
lainnya.

### 2.8 Modul, kartu, dan aturan

**Modul.** Setiap tulisan isi dimulai dengan modulnya. Modul yang dipakai
ditulis dengan versi persis ([`02-alamat.md`](../bentuk/02-alamat.md),
ALAMAT-11):

```
modul rudi/penyewaan@v3
  pakai uniti/barang@v2
```

Semua bagian sesudahnya milik modul itu, sampai ada `modul` berikutnya.

**Dua bentuk.** Setiap kartu dan aturan bisa ditulis dalam dua bentuk:

| Bentuk | Ciri | Dipakai di |
|---|---|---|
| **Bentuk lengkap** | Baris kepala, lalu bagian kartu baris demi baris | Modul yang akan dibekukan |
| **Bentuk ringkas** | Hanya baris kepala, dan untuk aturan, ungkapannya. Baris kepala aturan diakhiri `:` | Kutipan di dokumen standar dan di uji |

Bentuk ringkas tidak memuat label, arti, dan bagian kartu lain yang wajib, jadi
tidak cukup untuk modul yang dibekukan.

**Bagian kartu** ditulis satu per baris: kata bagian, spasi, lalu isinya. Isi
yang panjang boleh dilanjutkan di baris berikutnya, lebih menjorok daripada
kata bagiannya. Isi berupa teks bebas tidak perlu tanda petik. Kode bahasa
ditulis sesudah kata bagian dengan titik: `label.id`, `arti.en`.

| Bagian | Kata bagian |
|---|---|
| Label, arti, yang termasuk, yang tidak termasuk, catatan | `label.‹bahasa›`, `arti.‹bahasa›`, `termasuk.‹bahasa›`, `tidak_termasuk.‹bahasa›`, `catatan.‹bahasa›` |
| Induk konsep | `induk` |
| Tanda data pribadi **[sementara]** | `pribadi ya` atau `pribadi tidak` |
| Pesan penolakan syarat | `pesan.‹bahasa›` |
| Jembatan | `sama_persis`, `lebih_luas`, `lebih_sempit`, atau `mirip`, lalu alamat lengkap isi Uniti atau IRI lengkap |
| Aturan, di bentuk lengkap | `aturan:`, lalu ungkapannya di baris-baris berikutnya |

Bagian yang boleh muncul lebih dari sekali, seperti `termasuk`, ditulis
berulang.

**Jembatan** ([`05-hubungan.md`](../bentuk/05-hubungan.md) §2.5) ditulis di
kartu isi asalnya: kartu konsep, kartu sifat, atau pilihan yang ditulis
dengan baris kepala `pilihan … ke …`. Tujuannya alamat lengkap, karena
biasanya isi di modul yang tidak dipakai, atau IRI lengkap untuk standar luar
(HUBUNGAN-8):

```
pilihan bpjs ke uniti/pembayaran/CaraBayar
  label.id     BPJS Kesehatan
  sama_persis  apotek-ria/kasir/bpjs

konsep Kelas
  mirip        https://schema.org/Course
  catatan.id   Di schema.org, Course adalah mata pelajaran; di sini Kelas
               adalah kelompok siswa.
```

**Baris kepala:**

| Bagian | Baris kepala |
|---|---|
| Konsep | `konsep Sewa` |
| Sifat | `sifat tarif_harian : angka (uang/lama_waktu, posisi)` |
| Sifat banyak nilai | `sifat telepon : teks, banyak` |
| Daftar pilihan | `daftar Jabatan, tertutup` |
| Pilihan untuk daftar terbuka milik orang lain | `pilihan qris ke uniti/pembayaran/CaraBayar` |
| Berlaku untuk | `berlaku untuk Sewa:` |
| Sifat hitungan | `hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup` |
| Sifat hitungan dengan parameter | `hitungan Karyawan.gaji(bulan) : angka (uang, bertambah), tertutup` |
| Bantu | `bantu Sewa.masa : rentang` |
| Bantu tanpa konsep | `bantu kalikan(daftar, n) : kumpulan` |
| Syarat | `syarat Sewa.tidak_bentrok` |
| Sumbangan | `sumbangan sedang_disewa ke Barang.tersedia` |
| Contoh | `contoh sewa_tiga_malam` (§2.9) |

**Jenis nilai** ditulis dengan namanya: `teks`, `angka`, `ya_tidak`,
`tanggal`, `saat`, `pilihan ‹Daftar›`, atau `rujukan ‹Konsep›`. Untuk angka,
besaran dan arah ditulis di dalam kurung: `angka (uang, bertambah)`. Angka
tanpa besaran hanya menulis arahnya: `angka (posisi)`. Sifat dan sifat
hitungan yang banyak nilainya menulis `banyak` sesudah jenis nilainya:
`hitungan Barang.pemasok : rujukan Pihak, banyak, tertutup`. Hasil bantu boleh
juga nilai antara: `kumpulan`, `rekaman`, atau `rentang`.

**Di baris kepala aturan**, nama sebelum titik adalah konsep tempat aturan itu
berlaku, boleh dengan alamat lengkap. Nama sesudah titik adalah nama aturan
itu sendiri, dan alamatnya selalu di modul tempat ia ditulis. Jadi
`hitungan uniti/barang/Barang.nilai_sewa` di modul `rudi/penyewaan` membuat
sifat hitungan `rudi/penyewaan/nilai_sewa` untuk konsep milik `uniti`.

Di baris kepala sumbangan, `ke Barang.tersedia` menunjuk sifat hitungan
terbuka yang sudah ada, dan dicari seperti `x.s`.

**Pilihan** sebuah daftar ditulis satu per baris di bawah `pilihan:`.
**Berlaku untuk** ditulis satu sifat per baris, ditambah `wajib` bila sifat itu
wajib:

```
daftar Jabatan, tertutup
  label.id   Jabatan
  arti.id    Kedudukan seseorang dalam organisasi.
  pilihan:
    manajer
    staf

berlaku untuk Sewa:
  barang    wajib
  mulai     wajib
  selesai   wajib
  catatan
```

### 2.9 Contoh

Contoh ditulis sebagai bagian `contoh`, dengan bagian-bagian di
[`08-bukti.md`](../bentuk/08-bukti.md) §2.2:

| Bagian | Cara menulis |
|---|---|
| Macam | `macam hitung`, `macam terima`, atau `macam tolak` |
| Nama, penjelasan | `nama …`, `penjelasan …`, teks bebas |
| Domain | `domain penyewaan` |
| Zona waktu baku | `zona WIB`. Bila tidak ditulis: `UTC` ([`08-bukti.md`](../bentuk/08-bukti.md), BUKTI-29) |
| Fakta | `fakta`, lalu satu fakta per baris |
| Pertanyaan | `tanya r1.total_bayar  T: 6 Okt 2026  D: 6 Okt 2026 12.00` |
| Aksi | `aksi`, lalu satu fakta per baris |
| Hasil yang diharapkan | `hasil …` |
| Status | `status berlaku` (bila tidak ditulis), atau `status diganti`, ditambah `alasan …` dan `pengganti ‹contoh›` |

**Satu fakta per baris:**

```
‹label›: ‹hal› ‹sifat› ‹nilai› berlaku ‹waktu› dicatat ‹saat› ‹ragam› ‹sasaran›
```

| Bagian baris | Wajib? | Keterangan |
|---|---|---|
| `‹label›:` | Bila fakta ini menjadi sasaran fakta lain | Nama fakta di dalam contoh, misalnya `f1:` |
| `‹hal›` | wajib | Nama setempat: huruf kecil, angka, dan garis bawah, diawali huruf, misalnya `r1`, `tenda_besar` |
| `‹sifat›` | wajib | Nama singkat atau alamat lengkap; `jenis` untuk sifat dasar jenis |
| `‹nilai›` | Bila ragamnya punya nilai | Dibaca menurut jenis nilai sifatnya. Rujukan ditulis dengan nama setempat; nilai jenis ditulis dengan nama konsep |
| `berlaku ‹waktu›` | wajib | Tanggal atau saat |
| `dicatat ‹saat›` | Bila tidak ada di baris `fakta` | Lihat di bawah |
| `‹ragam› ‹sasaran›` | Bila bukan pernyataan | `mengganti f1`, `mengakhiri f1`, `mengoreksi f1`, `menarik f1`, `menghitamkan f1` **[sementara]** |

**Waktu dicatat.** Baris `fakta` boleh menyebut waktu dicatat untuk semua
fakta di bawahnya: `fakta dicatat 6 Okt 2026 10.00`. Baris fakta yang
menyebut `dicatat` sendiri memakai waktunya sendiri. Semua fakta awal dicatat
oleh aksi contoh baku.

**Waktu di dalam contoh.** Saat yang ditulis tanpa zona dibaca menurut zona
waktu baku contoh itu. Tanggal yang dipakai sebagai saat, misalnya
`dicatat 6 Okt 2026` atau `D: 7 Okt 2026`, dibaca sebagai awal hari itu
menurut zona yang sama ([`03-nilai.md`](../bentuk/03-nilai.md), NILAI-10).

**Fakta yang sama untuk beberapa contoh.** `fakta sama dengan ‹contoh›`
memakai semua fakta contoh lain, ditambah baris-baris yang ditulis di
bawahnya. Artinya sama dengan menyalin baris-baris itu.

**Pertanyaan.** `tanya ‹hal›.‹sifat›`, ditambah parameter di dalam kurung
bila ada, lalu `T:` dan `D:`. Parameter ditulis sebagai ungkapan:
`tanya org.pendapatan(rentang(1 Okt 2026, 1 Nov 2026))  T: 31 Okt 2026  D: 1 Nov 2026`.

**Aksi.** Baris `aksi` menyebut waktu dicatatnya, dan pelaku serta penyetuju
bila diperiksa aturan: `aksi dicatat 12 Okt 2026 09.00, pelaku sari,
penyetuju sari`. Bagian yang tidak ditulis diisi aksi contoh baku. Fakta-fakta
aksi ditulis di bawahnya, tanpa `dicatat`.

**Hasil yang diharapkan:**

| Macam | Cara menulis | Contoh |
|---|---|---|
| Nilai | Nilai tetap; rujukan dengan nama setempat | `hasil 150.000 IDR`, `hasil tenda` |
| Banyak nilai | Di dalam `[…]`; urutannya tidak dibandingkan | `hasil [tenda, kompor]` |
| Kosong | `kosong` | `hasil kosong` |
| Tidak dapat dihitung | `tidak dapat dihitung:` dan macam alasannya | `hasil tidak dapat dihitung: bukan satu` |
| Aksi diterima | `diterima` | `hasil diterima` |
| Aksi ditolak | `ditolak oleh` dan syarat atau nomor aturan bentuk, ditambah hal dan waktu berlaku bila perlu | `hasil ditolak oleh tidak_bentrok, hal r2, pada 12 Okt 2026` |

Contoh terima boleh ditambah pertanyaan sesudah aksi: sesudah
`hasil diterima`, tulis pasangan `tanya` dan `hasil` berikutnya.

### 2.10 Di dalam berkas lain

Tulisan dalam notasi acuan boleh diletakkan di dalam berkas Markdown, di blok
kode bertanda `uniti`. Semua blok `uniti` di satu berkas dibaca berurutan
sebagai satu tulisan. Teks di luar blok itu tidak dibaca mesin.

Blok kode tanpa tanda `uniti`, seperti contoh di dokumen bentuk, adalah
kutipan untuk dibaca manusia.

### 2.11 Tata tulis ringkas untuk mesin

Ringkasan ini untuk pembuat implementasi. Artinya sama dengan §2.2 sampai
§2.7. Ditulis dengan EBNF (ISO/IEC 14977): `[ ]` boleh tidak ada, `{ }` boleh
berulang, `|` salah satu.

```
ungkapan     = { "misalkan" nama "=" ungkapan AKHIR-BARIS } pilih ;
pilih        = "jika" ungkapan "maka" ungkapan "selain" "itu" ungkapan
             | ganti ;
ganti        = atau { "dengan" nama "=" atau } ;
atau         = dan { "atau" dan } ;
dan          = sangkal { "dan" sangkal } ;
sangkal      = "bukan" sangkal | banding ;
banding      = tambah [ ( "=" | "≠" | "<" | "≤" | ">" | "≥" | "dalam" ) tambah ] ;
tambah       = kali { ( "+" | "−" ) kali } ;
kali         = negatif { ( "×" | "÷" ) negatif } ;
negatif      = "−" negatif | pasca ;
pasca        = dasar { "." nama-isi [ "(" ungkapan { "," ungkapan } ")" ] } ;
dasar        = nilai-tetap | "ini" | "T" | "aksi_ini" | "sumbangan"
             | nama [ "(" [ argumen { "," argumen } ] ")" ]
             | "(" ungkapan ")" | rekaman | kumpulan ;
argumen      = [ nama-argumen ":" ] ( pengikat | ungkapan | satuan ) ;
pengikat     = ( nama | "(" nama "," nama ")" ) ":" ungkapan ;
rekaman      = "{" [ nama ":" ungkapan { "," nama ":" ungkapan } ] "}" ;
kumpulan     = "[" [ ungkapan { "," ungkapan } ] "]" ;

nilai-tetap  = angka [ "%" | satuan ] | teks [ "@" kode-bahasa ]
             | "ya" | "tidak" | tanggal [ jam zona ] ;
angka        = digit { digit | "." digit digit digit } [ "," digit { digit } ] ;
satuan       = unsur { ( "/" | "·" ) unsur } ;
unsur        = kode-satuan [ "²" | "³" ] ;
tanggal      = digit [ digit ] nama-bulan digit digit digit digit ;
jam          = digit digit "." digit digit [ "." digit digit ] ;
```

Yang tidak tertulis di ringkasan ini, dan diatur di teks:

- argumen mana yang berupa pengikat, satuan, atau ungkapan, menurut bentuk
  panggilan di §2.7;
- nama sesudah angka adalah satuan, kecuali nama bulan atau kata kunci;
- `AKHIR-BARIS` hanya berlaku bila tidak ada kurung yang masih terbuka;
- angka bertitik wajib bertitik di setiap tiga angka, dan `tanggal` dengan jam
  di dalam aturan wajib menyebut zona.

## 3. Aturan

**Kedudukan**

- **TULIS-1.** Aturan, contoh, dan kartu di dokumen standar dan di uji
  kesesuaian WAJIB ditulis dalam notasi acuan.
- **TULIS-2.** Format lain BOLEH dipakai bila artinya sama persis dengan
  tulisan dalam notasi acuan.
- **TULIS-3.** Bila lampiran ini berbeda dengan dokumen bentuk, yang WAJIB
  diikuti adalah dokumen bentuk.

**Huruf dan nilai tetap**

- **TULIS-4.** Tulisan WAJIB memakai UTF-8, dan lambang hitung WAJIB ditulis
  dengan lambang di §2.2. Tanda hubung TIDAK BOLEH dipakai sebagai tanda
  kurang.
- **TULIS-5.** Desimal WAJIB ditulis dengan koma. Titik pemisah ribuan, bila
  dipakai, WAJIB ada di setiap tiga angka.
- **TULIS-6.** Tanggal WAJIB menyebut tahunnya.
- **TULIS-7.** Saat di dalam aturan WAJIB menyebut zona waktunya. Saat di
  dalam contoh yang tidak menyebut zona WAJIB dibaca menurut zona waktu baku
  contoh itu.
- **TULIS-8.** Satuan WAJIB ditulis dengan kode dari daftar kode.

**Nama**

- **TULIS-9.** Nama singkat yang ditemukan di lebih dari satu modul WAJIB
  diganti dengan alamat lengkap.
- **TULIS-10.** Kata kunci di §2.5 TIDAK BOLEH dipakai sebagai nama antara
  atau nama aturan.
- **TULIS-11.** Nama antara TIDAK BOLEH sama dengan nama pilihan yang
  terlihat dari modulnya.

**Ungkapan**

- **TULIS-12.** Ungkapan WAJIB dibaca menurut urutan di §2.6. Perbandingan
  TIDAK BOLEH berantai.
- **TULIS-13.** `jika` WAJIB memakai `selain itu`.
- **TULIS-14.** `misalkan` WAJIB menempati barisnya sendiri.
- **TULIS-15.** Setiap panggilan operasi WAJIB mengikuti bentuk panggilannya
  di §2.7.

**Modul dan kartu**

- **TULIS-16.** Setiap tulisan isi WAJIB dimulai dengan `modul`, dan WAJIB
  menyebut setiap modul yang dipakainya dengan versi persis.
- **TULIS-17.** Modul yang akan dibekukan WAJIB memakai bentuk lengkap untuk
  setiap kartu dan aturannya. Bentuk ringkas BOLEH dipakai di kutipan.

**Contoh**

- **TULIS-18.** Setiap fakta di contoh WAJIB ditulis dalam satu baris menurut
  §2.9, dengan waktu berlaku dan waktu dicatat.
- **TULIS-19.** Fakta yang menjadi sasaran fakta lain WAJIB diberi label.
- **TULIS-20.** Hasil yang diharapkan WAJIB ditulis dengan salah satu cara di
  §2.9.

**Berkas**

- **TULIS-21.** Tulisan di dalam Markdown yang dibaca mesin WAJIB berada di
  blok kode bertanda `uniti`.

## 4. Contoh

**Penyewaan: modul dalam bentuk lengkap.**

```
modul rudi/penyewaan@v3
  pakai uniti/barang@v2

konsep Sewa
  label.id     Sewa
  arti.id      Pemakaian barang oleh penyewa untuk masa tertentu, dengan
               bayaran.
  termasuk.id  Sewa tenda untuk tiga malam.
  tidak_termasuk.id
               Penjualan tenda, karena barangnya berpindah pemilik.

sifat barang : rujukan Barang
  label.id     Barang yang disewa
  arti.id      Barang yang dipakai penyewa selama masa sewa.
  pribadi      tidak

sifat mulai : tanggal
  label.id     Mulai
  arti.id      Hari pertama masa sewa.
  pribadi      tidak

sifat selesai : tanggal
  label.id     Selesai
  arti.id      Hari barang dikembalikan. Hari ini tidak ikut dihitung.
  pribadi      tidak

sifat tarif_harian : angka (uang/lama_waktu, posisi)
  label.id     Tarif harian
  arti.id      Harga sewa barang untuk satu hari.
  pribadi      tidak

berlaku untuk Sewa:
  barang       wajib
  mulai        wajib
  selesai      wajib

berlaku untuk Barang:
  tarif_harian

bantu Sewa.masa : rentang
  aturan:
    rentang(ini.mulai, ini.selesai)

hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup
  label.id     Total bayar
  arti.id      Tarif harian barang dikali banyaknya hari dalam masa sewa.
  pribadi      tidak
  aturan:
    ini.barang.tarif_harian × lama(ini.masa, hari)

syarat Sewa.tidak_bentrok
  label.id     Tidak bentrok
  arti.id      Satu barang tidak disewakan dua kali pada hari yang sama.
  pesan.id     Barang ini sudah disewa pada sebagian masa itu.
  aturan:
    banyaknya(semua(Sewa, s: s ≠ ini dan s.barang = ini.barang
                            dan ada(irisan(s.masa, ini.masa)))) = 0

contoh sewa_tiga_malam
  macam        hitung
  nama         Sewa tiga malam
  penjelasan   Tenda bertarif 50.000 sehari disewa dari 6 sampai 9 Oktober.
               Tiga malam, jadi totalnya 150.000.
  zona         WIB
  fakta        dicatat 6 Okt 2026 10.00
    tenda  jenis         Barang           berlaku 1 Okt 2026
    f1: tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    r1     jenis         Sewa             berlaku 6 Okt 2026
    r1     barang        tenda            berlaku 6 Okt 2026
    r1     mulai         6 Okt 2026       berlaku 6 Okt 2026
    r1     selesai       9 Okt 2026       berlaku 6 Okt 2026
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 6 Okt 2026 12.00
  hasil        150.000 IDR

contoh tarif_naik_sesudah_sewa
  macam        hitung
  nama         Tarif naik sesudah sewa dicatat
  penjelasan   Tarif naik menjadi 60.000 sejak 1 November. Sewa Oktober
               tetap memakai tarif yang berlaku pada T.
  zona         WIB
  fakta        sama dengan sewa_tiga_malam
    f2: tenda  tarif_harian  60.000 IDR/hari  berlaku 1 Nov 2026  dicatat 20 Okt 2026  mengganti f1
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 21 Okt 2026
  hasil        150.000 IDR
```

Contoh kedua memakai semua fakta contoh pertama, lalu menambah satu
penggantian dengan sasaran `f1`. Baris tarif di contoh pertama diberi label
justru karena ia menjadi sasaran.

**Penyewaan: contoh tolak.**

```
contoh bentrok_satu_hari
  macam        tolak
  nama         Bentrok satu hari
  penjelasan   Tenda sudah dipesan untuk 10 sampai 13 Oktober. Sewa baru
               12 sampai 14 Oktober beririsan pada 12 Oktober.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    tenda  jenis    Barang        berlaku 1 Okt 2026
    r1     jenis    Sewa          berlaku 1 Okt 2026
    r1     barang   tenda         berlaku 1 Okt 2026
    r1     mulai    10 Okt 2026   berlaku 1 Okt 2026
    r1     selesai  13 Okt 2026   berlaku 1 Okt 2026
  aksi         dicatat 5 Okt 2026 15.00
    r2     jenis    Sewa          berlaku 5 Okt 2026
    r2     barang   tenda         berlaku 5 Okt 2026
    r2     mulai    12 Okt 2026   berlaku 5 Okt 2026
    r2     selesai  14 Okt 2026   berlaku 5 Okt 2026
  hasil        ditolak oleh tidak_bentrok, hal r2
```

**Sekolah: bentuk ringkas, untuk kutipan.**

```
modul contoh/sekolah@v1

konsep Kelas
konsep Siswa
sifat kelas : rujukan Kelas
sifat nilai_rata : angka (posisi)

berlaku untuk Siswa:
  kelas        wajib
  nilai_rata

hitungan Siswa.peringkat : angka (posisi), tertutup:
  1 + banyaknya(semua(Siswa, s: s.kelas = ini.kelas
                               dan s.nilai_rata > ini.nilai_rata))

contoh nilai_sama
  macam        hitung
  nama         Dua siswa dengan nilai sama
  penjelasan   Budi 88, Ani dan Citra sama-sama 84,9, Dodi 70. Ani dan
               Citra sama-sama di peringkat 2, dan Dodi di peringkat 4.
  fakta        dicatat 1 Des 2026
    k7a    jenis       Kelas   berlaku 1 Jul 2026
    budi   jenis       Siswa   berlaku 1 Jul 2026
    budi   kelas       k7a     berlaku 1 Jul 2026
    budi   nilai_rata  88      berlaku 1 Des 2026
    ani    jenis       Siswa   berlaku 1 Jul 2026
    ani    kelas       k7a     berlaku 1 Jul 2026
    ani    nilai_rata  84,9    berlaku 1 Des 2026
    citra  jenis       Siswa   berlaku 1 Jul 2026
    citra  kelas       k7a     berlaku 1 Jul 2026
    citra  nilai_rata  84,9    berlaku 1 Des 2026
    dodi   jenis       Siswa   berlaku 1 Jul 2026
    dodi   kelas       k7a     berlaku 1 Jul 2026
    dodi   nilai_rata  70      berlaku 1 Des 2026
  tanya        citra.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        2
```

Tanggal `dicatat 1 Des 2026` dibaca sebagai awal hari menurut zona `UTC`, karena contoh ini tidak menyebut
zona.

**Urutan baca.**

| Ditulis | Dibaca |
|---|---|
| `a + b × c` | `a + (b × c)` |
| `− jumlah(k) + 5` | `(− jumlah(k)) + 5` |
| `bukan ada(x) atau x = 0` | `(bukan ada(x)) atau (x = 0)` |
| `x dengan jumlah = x.jumlah × n` | salinan `x`, dengan `jumlah` diganti `x.jumlah × n` |
| `s.barang = ini dan T dalam s.masa` | `(s.barang = ini) dan (T dalam s.masa)` |

## 5. Bukan contoh

- **`1.5` untuk satu setengah.** Titik adalah pemisah ribuan. Ditulis `1,5`.
- **`harga - diskon`** dengan tanda hubung. Ditulis `harga − diskon`.
- **`terkecil(1,5)` untuk dua angka.** Itu satu angka. Ditulis `terkecil(1, 5)`.
- **`6 Okt` di contoh**, tanpa tahun. Ditulis `6 Okt 2026`.
- **`jika a maka b`** tanpa `selain itu`.
- **`0 < x < 10`.** Ditulis `0 < x dan x < 10`.
- **`misalkan x = 1, x + 1`** dalam satu baris.
- **`median(k, x: x.lama)`** untuk bantu pustaka. Bantu tidak menerima
  pengikat: `median(tiap(k, x: x.lama))`.
- **`(draf, diajukan)`** sebagai pasangan. Tidak ada pasangan di daftar
  operasi; yang dipakai rekaman: `{dari: draf, ke: diajukan}`.
- **`misalkan jumlah = …`.** `jumlah` adalah kata kunci.

## 6. Alasan

- **Lambang matematika, bukan huruf ASCII.** `×`, `÷`, dan `−` dibaca sama
  oleh semua orang, dan tidak bertabrakan dengan tanda hubung di nama modul
  atau garis miring di alamat dan satuan.
- **Koma desimal dan nama bulan Indonesia.** Notasi acuan dibaca oleh pemilik
  usaha di contoh, dan ditulis dengan kebiasaan yang sama seperti seluruh
  standar. Format mesin yang memakai ISO 8601 dan titik desimal boleh dibuat
  di lampiran lain.
- **Bentuk panggilan yang tetap.** Karena inti hitung tertutup, `x:` selalu
  bisa dibedakan antara argumen bernama dan pengikat, tanpa tanda tambahan.
- **`misalkan` per baris.** Paling mudah dibaca, dan tidak perlu tanda pemisah
  baru.
- **Bentuk lengkap dan bentuk ringkas.** Dokumen standar bisa mengutip aturan
  tanpa kartu yang panjang, sedangkan modul yang dibekukan tetap lengkap.
- **Satu fakta per baris.** Contoh bisa dibaca sebagai tabel oleh manusia, dan
  oleh mesin tanpa format lain.

Keputusannya: [`keputusan/0042`](../keputusan/0042-notasi-acuan.md).

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Ringkasan tata tulis | EBNF (ISO/IEC 14977) |
| Huruf | UTF-8 (RFC 3629), Unicode |
| Satuan | UCUM; mata uang ISO 4217 |
| Kode bahasa | BCP 47 |
| Tanggal dan saat untuk format mesin | ISO 8601 |
| Ungkapan | FEEL di DMN (OMG); CEL |
| Contoh "bila … maka …" | Gherkin (*Given*, *When*, *Then*) |
| Blok kode di berkas | *fenced code block* di CommonMark |

## 8. Pertanyaan terbuka

Tujuh celah arti di `06` dan `08` yang ditemukan saat menulis lampiran ini
sudah ditetapkan di dokumen bentuknya
([`keputusan/0043`](../keputusan/0043-pelengkap-dari-tata-tulis.md)).

1. **Padanan ASCII.** Apakah `*`, `<=`, dan sejenisnya boleh diterima sebagai
   padanan lambang, demi orang yang mengetik tanpa papan ketik khusus? Bila
   ya, `-` dan `/` tetap tidak bisa dipakai, karena sudah dipakai di nama dan
   alamat.
2. **Kata kunci dalam bahasa lain.** Notasi acuan memakai kata Indonesia:
   `jika`, `semua`, `jumlah`. Apakah perlu notasi dalam bahasa lain dengan arti
   yang sama persis, supaya standar bisa dipakai di negara lain?
3. **Format mesin.** Format JSON atau RDF dengan arti yang sama, untuk
   pertukaran antarimplementasi. Bila diperlukan, ditulis sebagai lampiran
   B.
4. **Daftar satuan dan zona waktu.** Daftar di §2.4 dipindahkan ke
   `isi/daftar-kode` saat isi ditulis (tahap 6).
