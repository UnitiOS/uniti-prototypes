# 0046. Gerbang temuan: kapan temuan boleh mengubah bentuk

Tanggal: 2026-10-20
Status: diterima

**Latar**
Setiap uji menemukan keadaan yang belum diatur standar. Penghitung acuan saja
sudah mencatat 32 temuan, A1 s.d. A32. Bila setiap temuan dijawab dengan
aturan baru, bentuk terus membesar dan pelan-pelan menjadi bahasa
pemrograman. Itu berlawanan dengan keputusan 0002: bentuk tetap, isi
bertumbuh.

Sebagian besar temuan itu bukan kekurangan bentuk:
- ada yang isi, misalnya daftar kode satuan yang belum beralamat (A29);
- ada yang salah tulis di contoh, misalnya contoh penolakan di 06 §2.12 (A30);
- banyak yang hanya terpikir saat menulis program, tanpa kasus yang
  membutuhkannya, misalnya satuan berpangkat lebih dari 3 (A22).

Sebaliknya, ke-38 kasus uji kertas dari 12 domain dan kelima titik batasnya
berjalan di penghitung acuan tanpa operasi atau bentuk baru (langkah 4 dan 5).

**Keputusan**
1. Sebuah temuan boleh mengubah bentuk hanya bila memenuhi **kedua** syarat:
   - **Muncul dari kasus.** Temuan itu ditemukan saat menulis atau
     menjalankan contoh untuk kebutuhan sebuah domain, bukan hanya terpikir
     sebagai kemungkinan.
   - **Tentang bentuk.** Teks standar tidak menyatakan apa yang harus
     dilakukan, sehingga mesin tidak bisa berjalan, atau dua implementasi yang
     sama-sama mengikuti teks bisa memberi hasil berbeda.
2. Temuan yang tidak memenuhi kedua syarat masuk ke salah satu golongan ini,
   dan tidak mengubah bentuk:
   - **Isi.** Ditulis di kamus, pustaka, atau daftar kode, mulai tahap 6.
   - **Perbaikan contoh.** Contoh atau penjelasan di dokumen bentuk yang
     tidak sesuai dengan aturannya diperbaiki. Aturannya tidak berubah.
   - **Ditunda.** Tetap dicatat di daftar temuan, tetapi tidak diputuskan.
3. **Keadaan yang ditunda tidak dijamin.** Hasilnya boleh berbeda
   antarimplementasi, dan penghitung acuan tetap berhenti dengan
   `BelumDiatur` di keadaan itu. Contoh adalah kontrak (0038), jadi contoh
   tidak boleh bergantung pada keadaan yang ditunda. Bila sebuah contoh
   ternyata membutuhkannya, temuan itu kini muncul dari kasus dan diperiksa
   lagi menurut nomor 1.
4. Temuan yang lolos gerbang dijawab dengan perubahan sekecil mungkin. Yang
   lebih dulu dicoba adalah menulisnya dengan bentuk yang sudah ada. Operasi
   baru tetap harus lolos ujian masuk inti (0045).
5. Penggolongan temuan yang belum diputuskan:

   | Temuan | Golongan | Alasan |
   |---|---|---|
   | A18 | Lolos, diputuskan di langkah 6 | Syarat di kasus P4 dan O2 bergantung padanya |
   | A22 s.d. A28 | Ditunda | Tidak ada kasus yang membutuhkannya |
   | A29 | Isi, tahap 6 | Daftar kode satuan adalah isi. Sampai saat itu kurs ditulis sebagai dua angka bersatuan, seperti K2 |
   | A30 | Perbaikan contoh, di langkah 6 | Aturannya jelas; hanya contoh di 06 §2.12 yang tidak sesuai |
   | A31 | Lolos, diputuskan di langkah 6 | Muncul dari O3, dan tanpa jawaban mesin berhenti |
   | A32 | Sudah ditetapkan di 06 §2.9 | Laporan sebelum dibekukan ditunda |

**Alternatif**
- *Setiap temuan diputuskan di standar.* Ditolak: bentuk membesar tanpa batas,
  dan setiap implementasi harus mengikuti setiap keputusan itu.
- *Bentuk dibekukan sekarang, dan semua temuan ditolak.* Ditolak: A31
  menunjukkan bahwa ada kasus nyata yang membuat mesin berhenti tanpa jawaban
  dari standar.
- *Hanya syarat "tentang bentuk", tanpa "muncul dari kasus".* Ditolak: hampir
  setiap temuan dari program lolos syarat itu, karena program selalu bisa
  membayangkan keadaan baru.

**Akibat**
- `uji/acuan/README.md`: gerbang disebut di cara kerja, dan setiap temuan
  yang belum diputuskan diberi golongannya.
- Langkah 6 penghitung acuan memutuskan A18 dan A31, dan memperbaiki contoh
  untuk A30.
- Temuan baru dari uji berikutnya langsung digolongkan menurut keputusan ini.
