# Standar Uniti

> **Archive.** The Uniti Standard is now maintained in English at
> https://github.com/UnitiOS/uniti-standard (tag `v0.1.0`). This folder is its
> Indonesian history and is no longer normative.
>
> **ARSIP.** Teks berbahasa Indonesia ini adalah arsip, tidak lagi normatif dan
> tidak lagi diubah. Standar Uniti v0.1.0 dikunci dalam bahasa Inggris di
> repositori tersendiri, https://github.com/UnitiOS/uniti-standard
> (tag `v0.1.0`), menurut keputusan `keputusan/0055`. Catatan seperti
> "(Indonesian archive, `uji/01-hitung.md`)" di sana menunjuk ke berkas di
> folder ini.

Standar Uniti adalah **bentuk bersama** untuk mencatat fakta, pengetahuan, dan
logika sebuah organisasi. Siapa pun yang mengikutinya, baik komunitas open
source, perusahaan, maupun lembaga di domain apa pun, bisa membuat isi yang
langsung dipakai bersama isi buatan orang lain, tanpa saling kenal dan tanpa
konflik.

> **Status: v0.1, draf. Sedang ditulis bertahap.**
> Belum ada bagian yang stabil. Semua isi masih boleh berubah sampai v0.1
> dibekukan.

---

## Dua bagian

| Bagian | Isinya | Sifatnya |
|---|---|---|
| **A. Bentuk** (`bentuk/`) | Cara mencatat apa pun: bentuk fakta, alamat, nilai, konsep, hubungan, aturan hitung, perubahan, bukti, kepemilikan | **Tetap.** Berlaku untuk semua domain. Hanya boleh bertambah, tidak pernah diubah |
| **B. Isi** (`isi/`) | Kamus bersama yang pertama (dimulai dari enterprise) dan daftar kode luar yang dipakai | **Fleksibel.** Boleh mengikuti standar luar, boleh dibuat sendiri, dan terus bertambah |

Perumpamaannya: bentuk adalah **tata bahasa**, kamus adalah **kata-kata
bersama**, dan modul adalah **cerita** yang ditulis setiap orang dengan tata
bahasa dan kata-kata itu. Penjelasan lengkapnya ada di
[`00-prinsip.md`](00-prinsip.md).

## Cara membaca

1. [`00-prinsip.md`](00-prinsip.md): tujuan, cakupan, dan prinsip yang mengikat
   seluruh standar.
2. [`01-istilah.md`](01-istilah.md): arti setiap istilah. Istilah dipakai
   dengan arti yang sama di semua dokumen.
3. `bentuk/`: bagian A, dibaca berurutan. Cara menulisnya ada di
   `lampiran/`.
4. `isi/`: bagian B.
5. `uji/`: bukti bahwa bentuknya bisa dipakai di domain yang berbeda-beda.
6. `keputusan/`: alasan di balik setiap keputusan, termasuk alternatif yang
   ditolak.
7. `kajian/`: bahan kajian untuk hal yang belum bisa diputuskan, seperti hukum,
   tata kelola, dan kepemilikan. **Bukan bagian dari standar.**

## Peta isi

| Dokumen | Isinya | Status |
|---|---|---|
| `00-prinsip.md` | Tujuan, cakupan, prinsip, kata aturan | draf |
| `01-istilah.md` | Daftar istilah | draf |
| `bentuk/01-fakta.md` | Bentuk satu fakta | draf |
| `bentuk/02-alamat.md` | Alamat unik dan permanen | draf |
| `bentuk/03-nilai.md` | Jenis nilai, angka dan satuan, tanggal dan saat, daftar pilihan | draf |
| `bentuk/04-konsep.md` | Kartu konsep dan kartu sifat, turunan, jenis dan peran | draf |
| `bentuk/05-hubungan.md` | Cara isi saling menunjuk, termasuk jembatan | draf |
| `bentuk/06-aturan-hitung.md` | Sifat hitungan, inti dan pustaka hitung, syarat, proyeksi | draf; uji kertasnya di [`uji/01-hitung.md`](uji/01-hitung.md) |
| `bentuk/07-perubahan.md` | Cara berubah tanpa merusak yang lama | draf |
| `bentuk/08-bukti.md` | Contoh sebagai kontrak, dan uji kesesuaian | draf |
| `bentuk/09-kepemilikan.md` | Siapa boleh menulis apa, dan cara bentuk berubah | ditunda ke v0.2, menunggu [`kajian/01-ekosistem.md`](kajian/01-ekosistem.md) ([`keputusan/0048`](keputusan/0048-kepemilikan-ke-v02.md)) |
| `lampiran/A-tata-tulis.md` | Notasi acuan: cara menulis aturan, contoh, dan kartu | draf |
| `isi/` | Kamus pertama, templat kartu, daftar kode, pustaka hitung ([`isi/README.md`](isi/README.md)) | draf |
| `uji/` | Uji kertas dan uji lainnya; bukan bagian standar ([`uji/README.md`](uji/README.md)) | `01-hitung` draf |
| `kajian/` | Bahan kajian: ekosistem, kekayaan intelektual, lisensi, tata kelola | bukan standar |

## Standar dan perangkat lunak

Standar ini **tidak menyebut perangkat lunak, database, atau bahasa pemrograman
apa pun.**

- Perangkat lunak, termasuk implementasi Uniti sendiri, adalah **pelaksana**
  standar.
- Bila perangkat lunak berbeda dengan standar, yang benar adalah **standar**,
  dan perangkat lunaknya yang harus diperbaiki.
- Notasi acuan, cara menulis yang dipakai di dokumen standar dan di uji
  kesesuaian, dirinci di [`lampiran/A-tata-tulis.md`](lampiran/A-tata-tulis.md).
  Format lain (misalnya YAML atau RDF) boleh dipakai bila artinya sama persis.
  Bentuknya sama, apa pun formatnya.

---

## Cara menulis dokumen standar

### Susunan dokumen bentuk

Setiap dokumen di `bentuk/` memakai susunan yang sama, supaya setiap dokumen
bisa dibandingkan satu sama lain dan mudah dibaca orang maupun mesin:

```
# Nama bentuk
Status: draf | usulan | dikunci | stabil

1. Tujuan          Masalah apa yang diselesaikan bentuk ini (2–3 kalimat)
2. Definisi        Apa bentuknya, setegas mungkin
3. Aturan          Bernomor; masing-masing memakai kata aturan (00-prinsip §6)
4. Contoh          Minimal dua contoh dari domain yang berbeda
5. Bukan contoh    Apa yang sengaja tidak termasuk
6. Alasan          Kenapa bentuknya begini, ringkas (rinciannya di keputusan/)
7. Standar luar    Padanannya, bila ada
8. Pertanyaan terbuka
```

Aturan diberi nomor tetap, misalnya `FAKTA-3`. Nomor yang sudah dipakai tidak
pernah dipakai ulang untuk aturan lain, termasuk bila aturannya kelak dicabut.

### Gaya bahasa

- Kalimat pendek. Satu aturan, satu kalimat.
- Setiap istilah dipakai sesuai [`01-istilah.md`](01-istilah.md). Istilah baru
  ditambahkan ke daftar istilah **sebelum** dipakai.
- Contoh selalu diambil dari **minimal dua domain yang berbeda**, misalnya
  toko dan klinik, supaya tidak ada aturan yang diam-diam hanya cocok untuk
  satu domain.
- Bagian A tidak boleh memuat istilah milik satu domain. Kata seperti
  "pelanggan", "barang", atau "pasien" hanya boleh muncul di contoh.

### Status sebuah dokumen

| Status | Artinya |
|---|---|
| **draf** | Sedang ditulis, bebas berubah |
| **usulan** | Lengkap dan sedang ditinjau |
| **dikunci** | Usulan yang tidak lagi ditambah. Perubahan hanya untuk penghalang yang ditemukan saat membangun sistem pertama, masing-masing dengan keputusan sendiri ([`keputusan/0052`](keputusan/0052-uji-singkat-lalu-dikunci.md)) |
| **stabil** | Disetujui. Sejak itu hanya boleh **bertambah**: aturan baru boleh ditambahkan, aturan yang ada tidak diubah artinya dan tidak dihapus |

### Tanda [sementara]

Bagian, aturan, atau istilah yang bertanda **[sementara]** sudah ditulis
bentuknya, tetapi masih bisa berubah karena bergantung pada pihak luar atau
pada diskusi yang belum selesai, misalnya soal hukum atau tata kelola
ekosistem. Setiap tanda [sementara] disertai keterangan apa yang masih
ditunggu. Sebuah dokumen tidak bisa menjadi **stabil** selama masih memuat
tanda [sementara] yang belum diselesaikan atau dikecualikan secara tertulis.

Daftar yang bertanda [sementara] saat ini:

| Bagian | Menunggu |
|---|---|
| `bentuk/01-fakta.md` §2.6, FAKTA-23 s.d. 25: penghitaman | Tinjauan hukum perlindungan data; kajian ekosistem, topik D2 |
| `bentuk/04-konsep.md` §2.8, KONSEP-20: tanda data pribadi | Tinjauan hukum perlindungan data, bersama penghitaman |
| `bentuk/06-aturan-hitung.md` §2.9 dan §2.15: nilai yang dihitamkan di dalam hitungan dan proyeksi | Mengikuti penghitaman |
| `bentuk/02-alamat.md` §2.5, ALAMAT-15: ‹akar› sementara `https://uniti.example` | Domain yang sebenarnya; kajian ekosistem, topik C1 ([`kajian/01-ekosistem.md`](kajian/01-ekosistem.md)). Diganti satu kali sebelum v0.1 stabil |

### Mengubah standar

Setiap keputusan yang membentuk standar dicatat di `keputusan/`, satu keputusan
satu berkas, dengan apa yang diputuskan, alasannya, dan alternatif yang
ditolak. Dokumen utama cukup berisi hasilnya.

Riwayat versi standar ada di [`PERUBAHAN.md`](PERUBAHAN.md).

### Bahasa

Standar ditulis dalam **bahasa Indonesia** selama dibentuk. Saat v0.1 dikunci,
seluruhnya diterjemahkan ke **bahasa Inggris** dan pindah ke direktorinya
sendiri. Teks Indonesia ini menjadi arsip
([`keputusan/0055`](keputusan/0055-dikunci-dalam-bahasa-inggris.md)). Padanan
bahasa Inggris setiap istilah sudah dicantumkan sejak awal di
[`01-istilah.md`](01-istilah.md).
