# Hubungan

Status: draf

## 1. Tujuan

Isi dibuat oleh banyak pembuat, dan setiap isi bersandar pada isi lain: konsep
turunan pada induknya, sifat pada konsep yang dirujuknya, modul pada kamus,
kamus pada standar luar. Bentuk hubungan menetapkan cara-cara isi boleh saling
menunjuk, siapa yang boleh menyatakannya, dan apa akibatnya, sehingga isi bisa
saling bersandar tanpa saling mengubah.

## 2. Definisi

### 2.1 Hubungan antar isi, bukan antar hal

Hubungan di dokumen ini menghubungkan **isi**: konsep, sifat, daftar pilihan,
dan pilihan. Hubungan antar **hal**, misalnya "pelanggan sewa R1 adalah Budi",
bukan hubungan dalam arti dokumen ini; itu fakta dengan sifat rujukan
([`03-nilai.md`](03-nilai.md) §2.7).

### 2.2 Daftar hubungan

Daftar hubungan adalah bentuk, dan tertutup. Hubungannya terbagi dua golongan.

**Hubungan susunan** menentukan bagaimana isi dipakai untuk mencatat fakta:

| Hubungan | Alamat | Dari → ke | Contoh |
|---|---|---|---|
| **jenis dari** | `standar/jenis_dari` | konsep → konsep | Sewa jenis dari Transaksi |
| **berlaku untuk** | `standar/berlaku_untuk` | sifat → konsep | `nomor_plat` berlaku untuk Barang |
| **merujuk ke** | `standar/merujuk_ke` | sifat → konsep | `pelanggan` merujuk ke Pihak |
| **memakai daftar** | `standar/memakai_daftar` | sifat → daftar pilihan | `cara_bayar` memakai daftar CaraBayar |
| **masuk daftar** | `standar/masuk_daftar` | pilihan → daftar pilihan | `qris` masuk daftar CaraBayar |

Hubungan susunan adalah bagian-bagian kartu yang dijelaskan di
[`04-konsep.md`](04-konsep.md) dan [`03-nilai.md`](03-nilai.md), ditulis di
sini sebagai satu daftar.

**Hubungan makna** menerangkan arti sebuah isi dengan menunjuk isi lain, tanpa
mengubah cara fakta dicatat:

| Hubungan | Alamat | Artinya |
|---|---|---|
| **diganti oleh** | `standar/diganti_oleh` | Isi yang usang ini digantikan oleh isi yang ditunjuk ([`07-perubahan.md`](07-perubahan.md) §2.3) |
| **sama persis** | `standar/sama_persis` | Artinya sama, dan boleh dipakai bergantian |
| **lebih luas** | `standar/lebih_luas` | Yang ditunjuk lebih luas artinya |
| **lebih sempit** | `standar/lebih_sempit` | Yang ditunjuk lebih sempit artinya |
| **mirip** | `standar/mirip` | Artinya dekat, tetapi tidak cukup sama untuk dipakai bergantian |

Empat hubungan terakhir disebut **jembatan**.

### 2.3 Siapa boleh menyatakan

| Hubungan | Siapa boleh menyatakan |
|---|---|
| jenis dari, merujuk ke, memakai daftar | Hanya pemilik isi asalnya, yaitu konsep turunan atau sifat itu |
| berlaku untuk | Siapa pun, di modulnya sendiri; wajib hanya bila dinyatakan pemilik konsepnya ([`04-konsep.md`](04-konsep.md) §2.3) |
| masuk daftar | Pemilik pilihan itu; ke daftar milik orang lain hanya bila daftarnya terbuka ([`03-nilai.md`](03-nilai.md) §2.6) |
| diganti oleh | Hanya pemilik isi yang usang |
| jembatan | Siapa pun, di modulnya sendiri, ke alamat mana pun |

Isi yang **ditunjuk** boleh milik siapa saja. Tidak ada hubungan yang
memerlukan izin pemilik isi yang ditunjuk, dan tidak ada hubungan yang
mengubah isi yang ditunjuk.

### 2.4 Hubungan berlaku lewat modul yang dipasang

Setiap hubungan ditulis di sebuah modul, dan hanya berlaku bagi organisasi yang
**memasang** modul itu. Dua organisasi yang memasang modul yang berbeda boleh
melihat sifat, pilihan, atau jembatan yang berbeda untuk konsep kamus yang
sama, tanpa saling mengganggu.

### 2.5 Jembatan

Jembatan menghubungkan isi Uniti dengan **standar luar** atau dengan **isi
lain di Uniti**:

- `uniti/pihak/Pihak` **mirip** `schema:Organization`;
- `uniti/umum/nama` **sama persis** `schema:name`;
- `ani/kasir/qris` **sama persis** `dewi/toko/qris`.

Jembatan menghubungkan isi yang sama macamnya: konsep dengan konsep, sifat
dengan sifat, pilihan dengan pilihan.

Jembatan adalah **keterangan**. Jembatan:

- tidak mengubah arti isi yang ditunjuk, dan tidak berlaku sebaliknya kecuali
  dinyatakan juga dari arah sebaliknya;
- tidak menciptakan fakta. Menggabungkan fakta yang dicatat dengan dua isi
  yang dijembatani, misalnya untuk laporan bersama, adalah aturan hitung
  ([`06-aturan-hitung.md`](06-aturan-hitung.md));
- tetap tercatat atas nama pembuatnya, sehingga pembaca bisa menilai seberapa
  ia mempercayainya.

Bila standar luar berubah atau hilang, isi Uniti tetap berarti sama
([`00-prinsip.md`](../00-prinsip.md) §5).

### 2.6 Yang belum disediakan

Dua hubungan yang dikenal di standar lain **sengaja belum** disediakan:

| Hubungan | Contoh | Kenapa belum |
|---|---|---|
| **kebalikan dari** | "menyewa" kebalikan dari "pelanggan" | Pertanyaan dari arah sebaliknya sudah bisa dijawab dengan membaca rujukan |
| **bagian dari** | roda bagian dari mobil | Antar hal sudah bisa dicatat dengan sifat rujukan; antar konsep belum terbukti perlu |

Keduanya boleh ditambahkan di versi standar berikutnya tanpa merusak isi yang
ada ([`00-prinsip.md`](../00-prinsip.md), P3 dan P4).

## 3. Aturan

**Daftar hubungan**

- **HUBUNGAN-1.** Setiap hubungan antar isi WAJIB salah satu dari hubungan di
  §2.2.
- **HUBUNGAN-2.** Daftar hubungan TIDAK BOLEH ditambah oleh isi.

**Siapa boleh menyatakan**

- **HUBUNGAN-3.** Hubungan WAJIB dinyatakan oleh pihak yang disebut di §2.3,
  di modul miliknya sendiri.
- **HUBUNGAN-4.** Hubungan TIDAK BOLEH mengubah isi yang ditunjuknya.
- **HUBUNGAN-5.** Sebuah hubungan WAJIB berlaku hanya bagi organisasi yang
  memasang modul tempat hubungan itu ditulis.

**Susunan**

- **HUBUNGAN-6.** Sisi asal dan sisi tujuan hubungan susunan WAJIB sesuai
  dengan kolom "dari → ke" di §2.2.
- **HUBUNGAN-7.** Hubungan susunan WAJIB menunjuk versi persis dari modul yang
  memiliki isi tujuannya ([`07-perubahan.md`](07-perubahan.md), UBAH-14).

**Jembatan**

- **HUBUNGAN-8.** Jembatan WAJIB menunjuk alamat yang permanen. Ke standar
  luar, alamat itu WAJIB berupa IRI.
- **HUBUNGAN-9.** Jembatan TIDAK BOLEH dipakai untuk menciptakan, mengubah,
  atau menolak fakta.
- **HUBUNGAN-10.** Jembatan SEBAIKNYA disertai catatan tentang perbedaan arti
  bila jenisnya mirip, lebih luas, atau lebih sempit.
- **HUBUNGAN-11.** Isi di kamus SEBAIKNYA memiliki jembatan ke standar luar
  bila padanannya ada ([`00-prinsip.md`](../00-prinsip.md), P8).
- **HUBUNGAN-12.** Jembatan WAJIB menghubungkan isi yang sama macamnya: konsep
  dengan konsep, sifat dengan sifat, atau pilihan dengan pilihan.

## 4. Contoh

**Penyewaan alat.**

| Pernyataan | Hubungan | Ditulis di modul |
|---|---|---|
| `rudi/penyewaan/Sewa` jenis dari `uniti/transaksi/Transaksi` | susunan | `rudi/penyewaan` |
| `rudi/penyewaan/pelanggan` merujuk ke `uniti/pihak/Pihak` | susunan | `rudi/penyewaan` |
| `rudi/penyewaan/nomor_plat` berlaku untuk `uniti/barang/Barang` | susunan | `rudi/penyewaan` |
| `rudi/penyewaan/Sewa` lebih sempit `schema:RentAction` | jembatan | `rudi/penyewaan` |

Kamus tidak berubah sedikit pun, dan semuanya tetap milik Rudi.

**Klinik dan kasir.** Kamus punya daftar terbuka
`uniti/pembayaran/CaraBayar`. Klinik Sehat menambah `klinik-sehat/kasir/bpjs`
ke daftar itu. Sebuah apotek menambah `apotek-ria/kasir/bpjs`. Klinik Sehat
lalu menyatakan `klinik-sehat/kasir/bpjs` **sama persis**
`apotek-ria/kasir/bpjs`, sehingga laporan gabungan keduanya bisa dihitung
bersama lewat aturan hitung.

**Sekolah.** `uniti/pendidikan/Kelas` **mirip** `schema:Course`, dengan catatan:
"di schema.org, Course adalah mata pelajaran; di sini Kelas adalah kelompok
siswa".

## 5. Bukan contoh

- **"Budi pelanggan dari sewa R1"** sebagai hubungan. Itu fakta.
- **Jembatan yang membuat sistem otomatis menyalin fakta** dari satu modul ke
  modul lain.
- **Rudi menyatakan `uniti/transaksi/Transaksi` jenis dari sesuatu.** Hanya
  pemilik Transaksi yang boleh menyatakan induknya.
- **Hubungan "dimiliki oleh" buatan sendiri** antar konsep. Daftar hubungan
  tertutup; kebutuhan seperti itu dicatat sebagai sifat rujukan.

## 6. Alasan

- **Daftar tertutup, dua golongan.** Hubungan susunan menentukan cara fakta
  dicatat dan diperiksa, sehingga harus sedikit dan pasti. Hubungan makna
  hanya menerangkan, sehingga aman ditulis siapa pun.
  ([`keputusan/0023`](../keputusan/0023-daftar-hubungan.md))
- **Jembatan oleh siapa pun, tanpa mengubah yang ditunjuk.** Isi bisa terus
  dihubungkan dengan dunia luar dan dengan isi lain tanpa menunggu siapa pun,
  dan tanpa ada yang bisa mengubah arti isi milik orang lain.
  ([`keputusan/0024`](../keputusan/0024-jembatan.md))

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| jenis dari | `rdfs:subClassOf` (W3C) |
| berlaku untuk | `rdfs:domain`; `schema:domainIncludes` |
| merujuk ke | `rdfs:range`; `schema:rangeIncludes` |
| masuk daftar | `skos:inScheme` (W3C) |
| diganti oleh | `dcterms:isReplacedBy`; `owl:deprecated` |
| Jembatan | `skos:exactMatch`, `skos:broadMatch`, `skos:narrowMatch`, `skos:closeMatch` (W3C) |
| Hubungan yang belum disediakan | `owl:inverseOf`; hubungan bagian-keseluruhan di ontologi |

## 8. Pertanyaan terbuka

1. **Jembatan yang saling bertentangan.** Bila dua modul yang dipasang
   menyatakan jembatan yang berlawanan untuk isi yang sama, apa yang dilakukan
   pembaca?
2. **Jembatan antarsifat dengan satuan berbeda.** Apakah "sama persis" boleh
   dipakai antara dua sifat angka yang besarannya sama tetapi biasa diisi
   dengan satuan berbeda?
