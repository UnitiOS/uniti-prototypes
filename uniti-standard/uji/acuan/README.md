# Penghitung acuan

Status: langkah 2 dari 6 selesai

Program kecil yang menjalankan aturan hitung **persis** menurut
[`bentuk/06-aturan-hitung.md`](../../bentuk/06-aturan-hitung.md), membaca
aturan dan contoh dalam notasi acuan
([`lampiran/A-tata-tulis.md`](../../lampiran/A-tata-tulis.md)), dan memeriksa
contoh menurut [`bentuk/08-bukti.md`](../../bentuk/08-bukti.md).

Seperti uji lainnya, penghitung acuan **bukan bagian dari standar**. Bila
program ini dan standar berbeda, yang benar adalah standar.

## Tujuan

1. Membuktikan bahwa teks standar cukup jelas untuk dijalankan mesin.
2. Membuktikan angka di uji kertas dengan mesin, termasuk titik batas yang
   belum teruji ([`periksa/01-hitung.md`](../periksa/01-hitung.md) §5).
3. Menjadi pembanding untuk implementasi kedua.

Kecepatan bukan tujuan.

## Cara kerja

- **Python 3, tanpa pustaka tambahan.** Angka dihitung dengan pecahan pasti
  (`fractions.Fraction`).
- **Tidak menebak.** Keadaan yang artinya belum ditetapkan standar
  menimbulkan `BelumDiatur`. Penghitung berhenti, dan keadaan itu dicatat
  sebagai temuan di bawah.
- **Tiga macam kegagalan dibedakan:** tidak dapat dihitung (hasil yang sah
  menurut 06 §2.9), belum diatur (celah di standar), dan kesalahan tulisan
  (aturan atau contoh yang ditulis salah).
- Setiap bagian program menunjuk aturan yang dijalankannya, misalnya
  `HITUNG-23`.
- Tidak ada pemanggilan model AI.

## Menjalankan

Dari folder ini:

```
python -I -m unittest discover -s operasi -t . -p "uji_*.py"
```

## Susunan

| Berkas | Isinya | Langkah |
|---|---|---|
| `program/nilai.py` | Angka pasti dan satuan, waktu, rentang, rekaman, kumpulan, kosong, tidak dapat dihitung | 2 |
| `program/operasi.py` | Operasi di 06 §2.5 yang tidak membaca fakta | 2 |
| `operasi/` | Uji kecil per aturan HITUNG, termasuk titik batas | 2 |
| `program/baca.py` | Pembaca notasi acuan | 3 |
| `program/hitung.py` | Penilai: fakta pada (*T*, *D*), `semua`, `pada`, `riwayat`, `lipat`, rekursi | 3 |
| `program/syarat.py` | Pemeriksaan aksi: terima atau tolak | 3 dan 6 |
| `program/contoh.py` | Menjalankan contoh dan membandingkan hasil persis | 3 |
| `kasus/` | 12 domain uji kertas, ditulis ulang dalam notasi acuan | 4 dan 5 |

## Langkah

| Langkah | Isinya | Status |
|---|---|---|
| 1 | Tata tulis: `lampiran/A-tata-tulis.md` | selesai |
| 2 | Nilai dan operasi, dengan uji kecil | selesai: 79 uji lulus |
| 3 | Pembaca dan penilai; contoh di `08` §4 | belum |
| 4 | 38 kasus uji kertas dalam notasi acuan | belum |
| 5 | Contoh batas tambahan | sebagian sudah diuji di langkah 2 |
| 6 | Syarat dan perubahan mundur | belum |

Titik batas dari laporan pemeriksaan yang sudah diuji di langkah 2: seri di
`bagi_habis` (K5), median genap (C2), 0,125 dibulatkan ke 0,01 (E3), hari
batas rentang (P1 8 Okt, R1 15 Jan 2027), dan batas `≤` (O2 tepat
10.000.000). Semuanya diuji lagi sebagai contoh lengkap di langkah 5.

## Temuan

Keadaan yang belum ditetapkan standar, ditemukan saat menulis program.
Program menimbulkan `BelumDiatur` di setiap tempat ini, kecuali yang
disebut lain.

| # | Temuan | Letak | Usulan |
|---|---|---|---|
| A1 | `rata` atas kumpulan kosong punya dua macam alasan di 06 §2.9: contoh "bagi nol" adalah rata-rata nol siswa, padahal `rata` juga tercantum di "kumpulan kosong". Program memakai **kumpulan kosong** | `operasi.rata` | Ganti contoh "bagi nol", misalnya harga per unit untuk jumlah unit nol |
| A2 | `ke_atas` dan `ke_bawah` untuk angka negatif | `operasi.bulatkan` | `ke_atas` ke bilangan yang lebih besar, `ke_bawah` ke yang lebih kecil |
| A3 | `bagi_habis` dengan total yang bukan kelipatan `ke`, misalnya 10,5 IDR dengan `ke: 1 IDR`: jumlah bagian tidak bisa tepat sama dengan total | `operasi.bagi_habis` | Tidak dapat dihitung, perlu dibulatkan |
| A4 | Cara membulatkan `pangkat` yang bukan bilangan bulat ke ketelitian `ke` | `operasi.pangkat` | Dibulatkan biasa ke kelipatan `ke` |
| A5 | `persentil` dengan `p` di luar 0 < p ≤ 1 | `operasi.persentil` | `p` wajib nilai tetap, sehingga diperiksa sebelum aturan dibekukan |
| A6 | `rentang(a, b)` dengan `b` sebelum `a` | `operasi.rentang` | Tidak dapat dihitung, dengan macam alasan baru **waktu terbalik** |
| A7 | Menggeser tanggal kurang dari satu hari, menggeser saat dengan bulan, dan selisih dua saat dalam bulan | `operasi.geser`, `operasi.selisih` | Bulan dan tahun hanya untuk tanggal. Tanggal hanya digeser dengan hari utuh, minggu, bulan, dan tahun |
| A8 | Median dengan banyak data genap untuk nilai yang bukan angka, misalnya tanggal | `operasi.median` | `median` hanya untuk angka |
| A9 | Sama dengan untuk kumpulan yang tidak berurutan | `operasi.sama` | Sama bila anggotanya sama, tanpa melihat urutan, seperti hasil banyak nilai di 08 §2.4 |
| A10 | Pemecah seri untuk anggota yang bukan hal di kumpulan tidak berurutan, misalnya hasil `kelompokkan` atau `sumbangan` | `operasi.urutkan` | Tidak dapat dihitung, dengan macam alasan baru **urutan tidak tentu** |
| A11 | Bila beberapa bagian tidak dapat dihitung dengan alasan berbeda, alasan mana yang dilaporkan. Contoh membandingkan macam alasan, jadi ini memengaruhi hasil contoh | penilai, langkah 3 | Bagian pertama menurut urutan hitung; kumpulan tidak berurutan dihitung menurut pemecah seri |
| A12 | `semua_benar` dan `ada_yang` atas anggota yang `tidak` dan anggota yang tidak dapat dihitung. Program menghitung semua anggota, sehingga hasilnya tidak dapat dihitung | `operasi.semua_benar` | Tulis di 06: ringkasan selalu menghitung semua anggota, berbeda dengan `dan` dan `atau` |
| A13 | `kurs` di `ubah` hanya dihitung bila mata uangnya berbeda. Uji kertas K2 bergantung pada ini, tetapi 06 belum menulisnya. Program sudah begini | `operasi.ubah` | Tulis di 06, seperti cabang `jika` yang tidak terpilih |
| A14 | Identitas di contoh dibuat baru dan acak (BUKTI-7), padahal pemecah seri memakai identitas sebagai urutan terakhir. Hasil contoh bisa berbeda dari satu jalan ke jalan berikutnya | penilai, langkah 3 | Di dalam contoh, identitas diurutkan menurut nama setempat |
