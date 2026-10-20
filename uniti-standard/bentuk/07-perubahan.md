# Perubahan

Status: draf

## 1. Tujuan

Isi selalu berkembang: modul mendapat konsep baru, aturan hitung diperbaiki,
konsep lama digantikan. Bentuk perubahan memastikan isi bisa terus berubah
tanpa pernah merusak fakta yang sudah dicatat dan tanpa merusak isi lain yang
memakainya.

Dokumen ini mengatur perubahan **isi**. Perubahan **fakta** diatur di
[`01-fakta.md`](01-fakta.md) §2.3.

## 2. Definisi

### 2.1 Draf dan versi

Sebuah modul punya dua keadaan:

| Keadaan | Artinya |
|---|---|
| **Draf** | Isi yang sedang ditulis. Belum bagian dari ekosistem: tidak boleh dirujuk dan tidak boleh dipakai mencatat fakta |
| **Versi** | Isi yang sudah **dibekukan**. Tidak pernah berubah lagi, selamanya |

Versi diberi nomor urut sederhana: 1, 2, 3, dan seterusnya. Setiap versi
mencatat nomornya, kapan dibekukan, oleh siapa, dan versi sebelumnya.

### 2.2 Jenis perubahan antarversi

Jenis perubahan antara dua versi **dihitung oleh mesin**, dengan
membandingkan keduanya alamat demi alamat. Pembuat tidak menyatakannya sendiri.

| Jenis | Artinya | Contoh |
|---|---|---|
| **Tambah** | Alamat yang belum ada di versi sebelumnya | sifat baru "tanggal kembali yang dijanjikan" |
| **Ubah** | Alamat yang sama, dengan keterangan atau aturan yang berbeda, tanpa mengubah artinya | label baru, deskripsi diperjelas, aturan hitung diperbaiki |
| **Usang** | Alamat yang ditandai tidak dianjurkan lagi | konsep lama dengan penggantinya |

**Tidak ada jenis "hapus".** Alamat yang sudah dibekukan tetap ada di setiap
versi berikutnya, paling jauh ditandai usang. Bila arti sebuah alamat berubah
secara mendasar, yang dibuat adalah alamat baru
([`02-alamat.md`](02-alamat.md), ALAMAT-9). Perubahan mana pada konsep, sifat,
dan daftar pilihan yang mengubah arti dirinci di
[`04-konsep.md`](04-konsep.md) §2.9.

Jenis perubahan menunjukkan **apa** yang berubah. **Akibatnya** pada angka
ditunjukkan oleh contoh: contoh dari versi lama dijalankan lagi, dan yang
tidak lulus dilaporkan sebagai **perilaku berubah**
([`08-bukti.md`](08-bukti.md) §2.7).

### 2.3 Usang

Konsep, sifat, pilihan, atau seluruh modul boleh ditandai **usang**, dengan
menyebut penggantinya bila ada. Fakta yang sudah dicatat dengannya tetap
terbaca. Isi baru diarahkan ke penggantinya.

### 2.4 Ditarik

Sebuah versi boleh ditandai **ditarik** bila ditemukan kesalahan serius,
misalnya aturan hitung yang menghasilkan angka salah. Versi yang ditarik:

- tidak bisa dipakai lagi oleh isi baru, dan tidak bisa dipasang lagi;
- tetap terbaca, begitu pula semua fakta yang sudah dicatat dengannya.

Menandai usang dan menarik adalah **pernyataan pemilik yang dicatat**, bukan
suntingan atas versinya. Versinya sendiri tetap tidak berubah.

### 2.5 Memakai modul lain

Sebuah modul yang memakai modul lain menyebut **versi persisnya**. Versi baru
dari modul yang dipakai tidak mengubah apa pun sampai pemakainya sendiri
membekukan versi baru yang menyebut versi itu.

### 2.6 Fakta dan versi

Setiap fakta menyebut versi yang dipakai saat ia dinyatakan (*versi acuan*,
[`01-fakta.md`](01-fakta.md)). Karena alamat tidak berubah antarversi, fakta
yang dicatat dengan versi lama tetap dibaca oleh versi baru tanpa perlu
dipindahkan atau diubah.

## 3. Aturan

**Versi**

- **UBAH-1.** Versi yang sudah dibekukan TIDAK BOLEH diubah atau dihapus.
- **UBAH-2.** Nomor versi WAJIB berurutan mulai dari 1, tanpa lompatan, dan
  TIDAK BOLEH dipakai ulang.
- **UBAH-3.** Setiap versi WAJIB mencatat nomornya, waktu dibekukan, siapa yang
  membekukan, dan versi sebelumnya.
- **UBAH-4.** Draf TIDAK BOLEH dirujuk oleh isi lain dan TIDAK BOLEH dipakai
  mencatat fakta.

**Jenis perubahan**

- **UBAH-5.** Jenis perubahan antara dua versi WAJIB dihitung dengan
  membandingkan keduanya, bukan dinyatakan oleh pembuatnya.
- **UBAH-6.** Setiap alamat yang ada di sebuah versi WAJIB tetap ada di setiap
  versi berikutnya.
- **UBAH-7.** Perubahan yang mengubah arti sebuah alamat TIDAK BOLEH dibuat
  pada alamat itu. Yang dibuat WAJIB alamat baru.

**Usang dan ditarik**

- **UBAH-8.** Penanda usang dan ditarik WAJIB berupa pernyataan pemilik yang
  dicatat, dan TIDAK BOLEH mengubah isi versinya.
- **UBAH-9.** Penanda usang SEBAIKNYA menyebut penggantinya.
- **UBAH-10.** Isi baru SEBAIKNYA TIDAK memakai alamat yang usang.
- **UBAH-11.** Versi yang ditarik TIDAK BOLEH dipakai oleh isi baru dan TIDAK
  BOLEH dipasang lagi.
- **UBAH-12.** Penarikan sebuah versi WAJIB menyebut alasannya.
- **UBAH-13.** Fakta yang dicatat dengan versi yang usang atau ditarik WAJIB
  tetap terbaca.

**Memakai modul lain**

- **UBAH-14.** Modul WAJIB menyebut versi persis setiap modul yang dipakainya.
- **UBAH-15.** Versi baru dari modul yang dipakai TIDAK BOLEH mengubah perilaku
  pemakainya sampai pemakainya membekukan versi baru yang menyebutnya.

## 4. Contoh

**Penyewaan alat.**
- Rudi membekukan `rudi/penyewaan` versi 2, yang menambah sifat "tanggal
  kembali yang dijanjikan". Mesin menghitung: satu **tambah**.
- Toko Kemah Ceria masih memakai versi 1, dan tidak ada yang berubah baginya.
  Ketika toko itu sendiri membekukan versi baru yang menyebut versi 2, sewa-sewa
  lama tetap terbaca, dengan sifat baru yang kosong.

**Klinik.**
- Modul jadwal punya konsep `Kunjungan` yang ternyata mencampur dua hal: janji
  temu dan kedatangan pasien.
- Versi 5 menambah dua konsep baru, `JanjiTemu` dan `Kedatangan`, dan menandai
  `Kunjungan` **usang** dengan menyebut keduanya sebagai pengganti.
- Catatan kunjungan lama tetap terbaca. Catatan baru memakai konsep yang baru.

**Versi yang ditarik.**
- Modul pembukuan versi 7 ternyata menjumlah pajak dua kali.
- Pemiliknya menarik versi 7 dengan alasan "pajak terhitung ganda", lalu
  membekukan versi 8.
- Organisasi yang belum memasang versi 7 tidak bisa memasangnya lagi.
  Organisasi yang sudah memasangnya tetap bisa membaca catatannya, dan diberi
  tahu bahwa versinya ditarik.

## 5. Bukan contoh

- **Memperbaiki salah ketik di versi 3 yang sudah dibekukan.** Perbaikannya
  menjadi versi 4.
- **Menghapus sifat yang tidak dipakai lagi dari versi berikutnya.** Sifat itu
  tetap ada dan ditandai usang.
- **Mengganti arti sifat "harga" dari harga sebelum pajak menjadi harga sesudah
  pajak di alamat yang sama.** Itu alamat baru.
- **Memakai "versi terbaru" dari modul lain.** Yang disebut selalu versi persis.

## 6. Alasan

- **Nomor urut, jenis perubahan dihitung mesin.** Pembuat bisa keliru
  menyatakan apakah perubahannya aman; hasil hitungan mesin tidak. Nomor urut
  juga mudah dipahami siapa pun.
  ([`keputusan/0012`](../keputusan/0012-versi-usang-ditarik.md))
- **Tidak ada hapus.** Isi lain dan fakta yang sudah tercatat bergantung pada
  alamat yang ada. Menghapusnya berarti merusak sesuatu di luar kendali
  pembuatnya.
- **Usang dan ditarik sebagai pernyataan.** Versi tetap tidak berubah, tetapi
  ekosistem tetap bisa diberi tahu bahwa sesuatu tidak dianjurkan lagi.
- **Versi persis.** Sebuah organisasi tidak boleh mengalami perubahan perilaku
  yang tidak pernah ia setujui.

## 7. Standar luar

| Bagian | Padanan |
|---|---|
| Versi yang tidak berubah | rilis bertanda di sistem paket perangkat lunak |
| Usang dengan pengganti | `owl:deprecated` (W3C), penanda *deprecated* di npm |
| Ditarik tanpa dihapus | *yank* di Cargo (Rust) dan *yanked release* di PyPI (Python) |
| Jenis perubahan | *Semantic Versioning*, tetapi di sini dihitung mesin, bukan dinyatakan pembuat |

## 8. Pertanyaan terbuka

1. **Di mana penanda usang dan ditarik dicatat.** Pernyataan itu perlu catatan
   milik ekosistem, bukan milik satu organisasi. Dibahas bersama
   kepemilikan di v0.2 ([`keputusan/0048`](../keputusan/0048-kepemilikan-ke-v02.md)) dan diskusi tentang ekosistem.
2. **Perubahan bentuk itu sendiri.** Cara Standar Uniti berubah versinya diatur
   di v0.2 ([`keputusan/0048`](../keputusan/0048-kepemilikan-ke-v02.md)).
