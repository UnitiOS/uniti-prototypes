# Percobaan: inti hitung dan pustaka hitung

Status: percobaan selesai; ditetapkan di [`keputusan/0045`](../../../keputusan/0045-inti-dan-pustaka-hitung.md)

Bukan bagian standar. Percobaan ini menguji usulan memisahkan daftar operasi
di `06` §2.5 menjadi dua:

- **inti**, operasi yang menjadi bentuk dan tidak berubah;
- **pustaka hitung**, operasi yang menjadi isi kamus, ditulis sebagai bantu
  tanpa konsep beralamat, berversi, dan membawa contoh.

Pertanyaannya: bisakah operasi yang memuat pilihan cara ditulis hanya dengan
inti, dan memberi hasil yang sama persis dengan operasi bawaan?

## Menjalankan

Dari folder `uji/acuan`:

```
python -m percobaan.inti
```

Saat percobaan pertama kali dijalankan, program masih memakai daftar operasi
lama. Inti dipasang dengan menambal program, hanya di proses itu. Sesudah
keputusan 0045, program sendiri memakai inti, sehingga tambalan itu tidak
diperlukan lagi. Operasi lama disimpan di `lama.py`, hanya sebagai pembanding.

## Yang dicoba

| Dikeluarkan dari daftar operasi | Ditulis di [`pustaka/hitung.md`](../pustaka/hitung.md) sebagai |
|---|---|
| `rata` | `rata(k)` |
| `median` | `median(k)`, dengan `diurutkan` dan `anggota_ke` |
| `persentil` | `persentil(k, p)` |
| `bulatkan` dengan tiga cara | `bulatkan(n, ke, cara)`, cara dari daftar `CaraBulat` |
| `bagi_habis` dengan tiga cara sisa | `bagi_habis(total, daftar, ke, sisa)` dan `menurut_anggota(daftar)` |
| `ubah` untuk mata uang | `ubah_uang(n, ke, kurs)` |

`pangkat` dan `ubah` untuk satuan fisik tidak dicoba; lihat "Yang belum
terjawab".

## Hasil

**Contoh.** 23 dari 23 contoh lulus dengan inti: 16 contoh dokumen bentuk, dan
7 contoh baru untuk pustaka. Setiap contoh baru gagal bila hasil yang
diharapkannya diubah.

**Perbandingan acak.** 6.400 masukan acak, termasuk kumpulan kosong, nilai
yang sama, angka negatif, bersatuan dan tanpa satuan, total yang bukan
kelipatan, bobot negatif dan nol, `p` di luar batas, serta kumpulan berurutan
dan tidak berurutan.

| Golongan | Banyaknya |
|---|---|
| Hasil sama persis | 4.953 |
| Sama-sama tidak dapat dihitung, macam alasannya menjadi *dinyatakan aturan* | 1.181 |
| Kesalahan tulisan (`p` di luar batas) menjadi tidak dapat dihitung saat dihitung | 266 |
| Hasil berbeda | **0** |

## Perubahan yang diperlukan inti

Saat percobaan, keempatnya diuji perlu: bila salah satu dimatikan, contoh atau
perbandingan gagal. Keempatnya kini ada di program.

| # | Perubahan | Tanpa perubahan ini |
|---|---|---|
| I1 | Operasi baru `kelipatan_bawah(n, ke: k)`: kelipatan `k` terbesar yang tidak lebih dari `n` | Tidak ada cara membulatkan sama sekali |
| I2 | Argumen bantu dihitung hanya bila dipakai, seperti `misalkan` (HITUNG-51) | `rupiah_tanpa_kurs` gagal: kurs dicari walaupun tidak perlu |
| I3 | Kunci `urut` boleh berupa hal, diurutkan menurut pemecah seri | `bagi_habis` atas kumpulan yang tidak berurutan tidak bisa ditulis: 837 perbandingan gagal |
| I4 | Anggota yang seri tetapi sama persis tidak memerlukan pemecah seri | `median` dan `persentil` dengan nilai kembar tidak dapat dihitung: 280 perbandingan dan 2 contoh gagal |

I4 adalah **cacat di standar sekarang**, bukan hanya kebutuhan pustaka.
Menurut HITUNG-18 sesudah keputusan 0044, `lipat` atas angka 7 dan 7 dari
kumpulan yang tidak berurutan tidak dapat dihitung karena urutan tidak tentu,
padahal urutan dua angka yang sama tidak mengubah hasil apa pun.

## Yang berubah bagi penulis aturan

- **Macam alasan.** Kegagalan yang diperiksa pustaka sendiri, seperti
  kumpulan kosong, bobot tidak sah, dan total bukan kelipatan, menjadi
  *dinyatakan aturan* dengan keterangannya. Macam alasan bawaan hanya untuk
  kegagalan inti.
- **Pemeriksaan sebelum dibekukan hilang** untuk `p` di `persentil`
  (HITUNG-50). Kesalahannya baru terlihat saat dihitung.
- **Pengikat tidak bisa diberikan ke bantu.** `median(k, x: x.lama)` ditulis
  `median(tiap(k, x: x.lama))`.
- **Urutan dibuat jelas oleh pemakai.** `bagi_habis` bawaan diam-diam memakai
  pemecah seri untuk kumpulan yang tidak berurutan. Di pustaka, pemakai
  menulis `menurut_anggota(…)` lebih dulu; tanpa itu, kesalahan tulisan
  (HITUNG-18).
- **Argumen tanpa nama.** `bulatkan(n, 1, biasa)` kurang jelas dibanding
  `bulatkan(n, ke: 1, cara: biasa)`.

## Yang belum terjawab

1. **Contoh untuk bantu tanpa konsep.** 08 hanya mengenal `tanya hal.sifat`,
   sehingga pustaka harus dicontohkan lewat konsep tumpuan (`Kelompok`).
2. **Jenis parameter dan hasil bantu.** Bantu tidak bisa menyatakan "angka
   atau tanggal", sehingga `persentil` pustaka hanya untuk angka, sedangkan
   bawaan juga untuk tanggal. Parameter bantu juga tidak berjenis.
3. **`pangkat`.** Tidak bisa ditulis dengan inti: tidak ada perulangan
   sebanyak *n* kali, dan pangkat pecahan memerlukan pencarian yang panjangnya
   tidak tetap. Ditetapkan di 0045: pangkat bilangan bulat tetap di inti,
   seperti `×`; pangkat pecahan keluar sampai ada kasus nyata.
4. **`ubah` untuk satuan fisik.** Tidak dicoba. Ditetapkan di 0045: `ubah`
   tetap di inti untuk satuan yang faktornya tetap, karena tidak bisa ditulis
   dengan operasi lain dan tidak memuat pilihan cara.
5. **Bulan kalender.** 31 Januari + 1 bulan adalah konvensi, dan sebagian
   domain memakai konvensi lain (misalnya 30/360). Belum dicoba.
6. **Nama pilihan tidak boleh sama dengan nama operasi.** `terbesar` diganti
   `pecahan_terbesar`.
