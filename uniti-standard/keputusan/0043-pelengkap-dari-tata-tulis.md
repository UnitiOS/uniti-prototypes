# 0043. Tujuh pelengkap arti yang ditemukan saat menulis tata tulis

Tanggal: 2026-10-19
Status: diterima

**Latar**
Menulis tata tulis (`lampiran/A-tata-tulis.md`) memaksa setiap operasi
dibaca setepat mesin. Ternyata ada tujuh hal yang dipakai di uji kertas atau
di dokumen bentuk, tetapi artinya belum ditetapkan.

**Keputusan**
1. **Hasil `bagi_habis`** adalah kumpulan berurutan berisi rekaman
   `{anggota, bagian}`, satu untuk setiap anggota, dengan urutan kumpulan yang
   dibagi, atau pemecah seri bila kumpulan itu tidak berurutan.
2. **Bagian sebuah rentang** dibaca dengan `r.mulai` dan `r.selesai`.
3. **Sama dengan untuk nilai antara.** Dua rekaman sama bila nama
   bagian-bagiannya sama dan setiap bagiannya sama. Dua kumpulan berurutan sama
   bila anggotanya sama, dengan urutan yang sama.
4. **`sumbangan`** menjadi operasi di golongan Ambil, hanya untuk aturan
   hitungan terbuka: kumpulan hasil semua sumbangan dari modul yang dipasang.
   Aturan HITUNG-49.
5. **Satuan sebagai nilai.** Setiap satuan adalah pilihan dari daftar kode
   satuan. `satuan(n)` menghasilkan pilihan itu, sehingga bisa dibandingkan
   dengan sifat seperti mata uang asal sebuah kurs.
6. **Zona waktu baku sebuah contoh** menjadi bagian contoh yang boleh ditulis.
   Bila tidak ditulis, UTC. Aturan BUKTI-29.
7. **Fakta awal di contoh** tidak diperiksa oleh syarat maupun sifat wajib.
   Yang diperiksa hanya aksi di contoh terima dan contoh tolak. Aturan
   BUKTI-30.

**Alternatif**
- *Hasil `bagi_habis` dengan nama bagian yang ditulis pemakai*, seperti
  `{departemen, jumlah}` di uji kertas. Ditolak: nama bagian yang tetap
  membuat hasilnya bisa dibaca aturan mana pun.
- *Zona waktu baku contoh mengikuti organisasi pemilik modul.* Ditolak: hasil
  contoh akan bergantung pada siapa yang menjalankannya.
- *Fakta awal diperiksa seperti aksi.* Ditolak: setiap contoh harus memuat
  semua sifat wajib, termasuk yang tidak ada hubungannya dengan yang
  dicontohkan.

**Akibat**
- `06-aturan-hitung` §2.5, §2.6, §2.11; `08-bukti` §2.2, §2.3; `03-nilai`
  §2.3.
- Uji kertas K4, K5, dan O3 ditulis ulang dengan bentuk ini saat dijalankan
  oleh penghitung acuan.
