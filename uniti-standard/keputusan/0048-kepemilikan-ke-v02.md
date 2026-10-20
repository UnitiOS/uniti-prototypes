# 0048. Kepemilikan pindah ke v0.2

Tanggal: 2026-10-20
Status: sebagian diganti oleh 0052. Butir 4: uji skala dan implementasi kedua
pindah ke sistem pertama.

**Latar**
Menurut keputusan 0004, tahap 4 berisi aturan hitung, bukti, dan
kepemilikan. `06-aturan-hitung` dan `08-bukti` sudah draf dan sudah diuji
penghitung acuan. `09-kepemilikan` ditunda sejak awal, karena menunggu
`kajian/01-ekosistem`. Isinya pendaftaran pemilik, tata kelola, dan cara
bentuk berubah, yang lebih banyak menyangkut hukum dan tata kelola daripada
bentuk.

Bentuk lain tidak memerlukan 09 untuk bisa dipakai dan diuji. Yang
menunggunya hanya beberapa pertanyaan terbuka.

**Keputusan**
1. `09-kepemilikan` tidak termasuk v0.1. Dokumen itu ditulis untuk v0.2,
   sesudah `kajian/01-ekosistem`.
2. Bagian v0.1 yang menunjuk ke 09 tetap seperti sekarang, dan dibaca sebagai
   pertanyaan terbuka untuk v0.2:
   - cara mendaftarkan dan memegang nama pemilik (`02` ALAMAT-5). v0.1 hanya
     mewajibkan nama pemilik unik;
   - tempat penanda usang dan ditarik dicatat, dan cara bentuk sendiri
     berubah (`07` §8);
   - kapan sebuah modul dipasang (`06` §8 pertanyaan 8);
   - istilah modul, pemilik, dan memasang di `01-istilah`, yang ditandai
     sementara.
3. Tahap 4 selesai untuk v0.1 dengan `06` dan `08`. Urutan tahap tetap: 5,
   lalu 6, lalu 7.
4. Uji skala dan uji implementasi kedua (`uji/01-hitung.md` §7) dikerjakan di
   tahap 7, bersama perbandingan dengan sistem. Implementasi Uniti sendiri
   bisa menjadi implementasi kedua dengan menjalankan contoh yang sama dengan
   penghitung acuan.

**Alternatif**
- *Menulis kajian ekosistem lalu 09 sebelum tahap 5.* Ditolak: v0.1 tertahan
  oleh pertanyaan hukum dan tata kelola, padahal bentuk tidak berubah karenanya.
- *Menghapus kepemilikan dari cakupan standar.* Ditolak: siapa boleh menulis
  apa tetap bagian dari bentuk. Yang ditunda hanya waktunya.

**Akibat**
- `README.md`: status 09 menjadi "ditunda ke v0.2".
- Keputusan 0004 sebagian diganti: kepemilikan pindah dari tahap 4 ke v0.2.
- `uji/01-hitung.md` §7: uji skala dan implementasi kedua di tahap 7.
