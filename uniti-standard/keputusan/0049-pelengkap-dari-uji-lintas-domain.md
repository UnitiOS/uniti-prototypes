# 0049. Pelengkap dari uji lintas domain

Tanggal: 2026-10-20
Status: diterima

**Latar**
Tahap 5 menguji bagian bentuk yang belum tersentuh oleh 125 contoh
penghitung acuan: `07-perubahan`, jembatan dan pilihan lintas modul di
`05-hubungan`, serta kontrak antarversi dan antarmodul di `08` §2.7 dan §2.8
([`uji/02-lintas-domain.md`](../uji/02-lintas-domain.md)). Keempat uji, U1
sampai U4, lulus tanpa bentuk baru.

Kontrak antarversi juga tidak memerlukan bentuk baru. Contoh punya alamat
(02 §2.1), dan setiap alamat sebuah versi tetap ada di versi berikutnya
(UBAH-6), jadi versi baru selalu memuat contoh versi lama.

Satu celah lolos gerbang temuan (0046). Notasi acuan tidak punya cara menulis
jembatan, padahal jembatan adalah bagian kartu (`04` §2.1). Akibatnya contoh
klinik dan apotek di `05` §4 tidak bisa ditulis di modul.

**Keputusan**
1. **Jembatan ditulis sebagai bagian kartu** di lampiran A §2.8: kata
   hubungannya (`sama_persis`, `lebih_luas`, `lebih_sempit`, atau `mirip`),
   lalu alamat lengkap isi Uniti, atau IRI lengkap untuk standar luar.
   Jembatan ditulis di kartu isi asalnya, sehingga selalu di modul pemiliknya
   (HUBUNGAN-3).
2. Ditunda menurut 0046, karena tidak ada kasus yang membutuhkannya:
   - notasi untuk penanda usang dan ditarik. Keduanya pernyataan pemilik di
     luar versi (`07` §2.4), dan tempatnya ditunda ke v0.2 (0048);
   - jembatan untuk pilihan yang ditulis di dalam daftarnya sendiri, karena
     pilihan seperti itu tidak punya kartu;
   - arti menghapus `berlaku untuk` di versi berikutnya.

**Alternatif**
- *Baris kepala sendiri, `jembatan ‹alamat› sama_persis ‹alamat›`.* Ditolak:
  `04` sudah menjadikan jembatan bagian kartu, dan baris sendiri memungkinkan
  jembatan dari isi milik orang lain.

**Akibat**
- `lampiran/A-tata-tulis.md` §2.8: bagian kartu jembatan, dengan contoh.
- Penghitung acuan membaca jembatan, memeriksa HUBUNGAN-8 dan HUBUNGAN-12,
  dan membandingkan dua versi sebuah modul (`program/versi.py`).
