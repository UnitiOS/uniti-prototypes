# Istilah

Status: draf

Setiap istilah di standar ini dipakai dengan arti di bawah, dan hanya dengan
arti itu. Istilah baru ditambahkan ke sini **sebelum** dipakai di dokumen lain.
Istilah yang masih ditandai *(sementara)* akan ditegaskan di dokumen bentuk
yang disebut di kolom terakhir.

## Istilah umum

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Standar Uniti** | Uniti Standard | Bentuk bersama untuk mencatat fakta, pengetahuan, dan logika organisasi, beserta isi bersamanya yang pertama | `00-prinsip` |
| **Organisasi** | organisation | Siapa pun yang mencatat kegiatannya: usaha, klinik, sekolah, lembaga, komunitas | — |
| **Domain** | domain | Satu bidang kegiatan dengan kebutuhannya sendiri, misalnya penyewaan, kesehatan, pendidikan | — |
| **Bentuk** | form | Cara mencatat apa pun, yang sama untuk semua domain. Lapis yang distandarkan secara ketat | `00-prinsip` |
| **Isi** | content | Apa pun yang ditulis dalam bentuk: konsep, sifat, aturan hitung, contoh. Kamus dan modul adalah isi | `00-prinsip` |
| **Kamus** | shared vocabulary | Isi yang dipakai bersama oleh banyak organisasi di banyak domain | `isi/README` |
| **Modul** | module | Satu wadah isi milik satu pemilik, dengan versi. Kamus juga disampaikan sebagai modul | `bentuk/09-kepemilikan` *(sementara)* |
| **Pemilik** | owner | Pihak yang berhak menulis isi di bawah sebuah alamat | `bentuk/09-kepemilikan` |
| **Implementasi** | implementation | Perangkat lunak yang melaksanakan standar | `00-prinsip` |

## Fakta

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Hal** | entity | Apa pun yang bisa dibicarakan: orang, barang, kejadian, janji, dokumen. Setiap hal punya identitas sendiri | `bentuk/01-fakta` |
| **Fakta** | fact | Satu pernyataan tentang satu hal: subjek, sifat, dan nilai, beserta waktu dan asal-usulnya | `bentuk/01-fakta` |
| **Subjek** | subject | Hal yang dibicarakan oleh sebuah fakta | `bentuk/01-fakta` |
| **Sifat** | property | Apa yang dikatakan tentang subjek, misalnya nama, harga, atau pelanggannya | `bentuk/01-fakta` |
| **Nilai** | value | Isi sebuah sifat untuk satu subjek: teks, angka, tanggal, atau hal lain yang dirujuk | `bentuk/03-nilai` |
| **Waktu berlaku** | valid time | Sejak kapan sebuah fakta benar di dunia | `bentuk/01-fakta` |
| **Waktu dicatat** | recorded time | Sejak kapan sebuah fakta diketahui dan dicatat | `bentuk/01-fakta` |
| **Asal-usul** | provenance | Siapa yang menyatakan sebuah fakta, lewat aksi apa, dan dari sumber apa | `bentuk/01-fakta` |
| **Koreksi** | correction | Fakta baru yang menggantikan fakta lama, tanpa menghapusnya | `bentuk/01-fakta` |
| **Penarikan** | retraction | Fakta baru yang menyatakan fakta lama tidak berlaku lagi, tanpa memberi penggantinya | `bentuk/01-fakta` |

## Alamat dan perubahan

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Alamat** | address (IRI) | Nama unik dan permanen untuk sebuah konsep, sifat, atau modul, yang memuat pemiliknya | `bentuk/02-alamat` |
| **Versi** | version | Satu keadaan sebuah modul yang sudah dibekukan dan tidak pernah berubah lagi | `bentuk/07-perubahan` |
| **Membekukan** | seal | Menjadikan sebuah versi tetap, setelah semua pemeriksaannya lulus | `bentuk/07-perubahan` |

## Isi

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Konsep** | concept (class) | Satu jenis hal, misalnya "transaksi" atau "pasien" | `bentuk/04-konsep` |
| **Kartu konsep** | concept card | Keterangan baku sebuah konsep: arti, contoh, bukan-contoh, hubungan, label, jembatan | `bentuk/04-konsep` |
| **Label** | label | Nama sebuah konsep atau sifat dalam bahasa manusia tertentu | `bentuk/04-konsep` |
| **Hubungan** | relation | Cara satu konsep berkaitan dengan konsep lain. Daftar jenisnya tertutup | `bentuk/05-hubungan` |
| **Jembatan** | mapping | Hubungan yang menyatakan sebuah konsep Uniti sama atau mirip artinya dengan konsep di standar luar atau di modul lain | `bentuk/05-hubungan` |
| **Daftar kode** | code list | Daftar nilai baku dari standar luar yang dipakai langsung, misalnya kode mata uang | `isi/daftar-kode` |
| **Aturan hitung** | derivation rule | Cara sebuah angka diturunkan dari fakta, misalnya jumlah atau selisih | `bentuk/06-aturan-hitung` |
| **Contoh** | example | Beberapa fakta beserta hasil yang harus keluar darinya, sebagai bukti bahwa logika sebuah isi benar | `bentuk/08-bukti` |

## Aturan

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Kata aturan** | requirement keyword | WAJIB, TIDAK BOLEH, SEBAIKNYA, SEBAIKNYA TIDAK, BOLEH | `00-prinsip` §6 |
| **Mengikuti standar** | conformance | Keadaan isi atau perangkat lunak yang memenuhi semua aturan WAJIB dan TIDAK BOLEH | `00-prinsip` §7 |
