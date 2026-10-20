# Membaca fakta yang riwayatnya dibetulkan

Tahap 7, uji singkat 7.3 ([`uji/03-uji-singkat.md`](../../03-uji-singkat.md)),
untuk penghalang P1 sampai P4. Keputusannya
[`keputusan/0053`](../../../keputusan/0053-membaca-fakta-yang-dibetulkan.md)
dan [`keputusan/0054`](../../../keputusan/0054-pilihan-acuan-ke-teks.md).

Sebelum keputusan itu, dua kasus pertama membaca **dua nilai sekaligus** untuk
sifat yang satu nilainya, dan kasus ketiga menerima koreksi yang membuat stok
negatif.

## Sifat yang satu nilainya: satu garis waktu

Tarif adalah satu nilai pada satu waktu. Nilainya pada *T* adalah fakta
tersisa yang waktu berlakunya paling akhir, tetapi tidak lewat dari *T*
(01 §2.5 langkah 3).

```uniti
modul acuan/tarif@v1

konsep Barang
sifat tarif : angka (uang, posisi)
sifat langganan : ya_tidak

berlaku untuk Barang:
  tarif
  langganan

hitungan Barang.tarif_berlaku : angka (uang, posisi), tertutup:
  ini.tarif

hitungan Barang.langganan_berlaku : ya_tidak, tertutup:
  ini.langganan

contoh salah_ketik_tarif_baru
  macam        hitung
  nama         Salah ketik pada tarif baru
  penjelasan   Tarif 150 sejak Januari, diganti 175 sejak November. Ternyata
               salah ketik: yang benar 180. Pada Desember tarifnya 180, bukan
               150 dan 180 sekaligus.
  zona         WIB
  fakta        dicatat 1 Jan 2026
    b        jenis   Barang    berlaku 1 Jan 2026
    f10: b   tarif   150 IDR   berlaku 1 Jan 2026
    f11: b   tarif   175 IDR   berlaku 1 Nov 2026   dicatat 1 Nov 2026   mengganti f10
    f12: b   tarif   180 IDR   berlaku 1 Nov 2026   dicatat 2 Nov 2026   mengoreksi f11
  tanya        b.tarif_berlaku   T: 15 Des 2026   D: 20 Des 2026
  hasil        180 IDR

contoh tanggal_perubahan_dimajukan
  macam        hitung
  nama         Perubahan tarif ternyata lebih awal
  penjelasan   Tarif 90 sejak Juli 2025, diganti 100 sejak 1 Februari 2026.
               Ternyata perubahannya 1 Januari, jadi penggantian itu
               dikoreksi dengan waktu berlaku 1 Januari. Pada 15 Januari
               tarifnya 100, bukan 90 dan 100 sekaligus.
  zona         WIB
  fakta        dicatat 1 Jul 2025
    b        jenis   Barang    berlaku 1 Jul 2025
    f20: b   tarif   90 IDR    berlaku 1 Jul 2025
    f21: b   tarif   100 IDR   berlaku 1 Feb 2026   dicatat 1 Feb 2026   mengganti f20
    f22: b   tarif   100 IDR   berlaku 1 Jan 2026   dicatat 5 Feb 2026   mengoreksi f21
  tanya        b.tarif_berlaku   T: 15 Jan 2026   D: 1 Mar 2026
  hasil        100 IDR

contoh salah_ketik_tidak_menyentuh_tarif_lama
  macam        hitung
  nama         Tarif sebelum November tetap
  penjelasan   Koreksi atas tarif November tidak mengubah tarif Oktober.
  zona         WIB
  fakta        sama dengan salah_ketik_tarif_baru
  tanya        b.tarif_berlaku   T: 15 Okt 2026   D: 20 Des 2026
  hasil        150 IDR

contoh perubahan_juni_baru_diketahui
  macam        hitung
  nama         Perubahan di tengah riwayat
  penjelasan   Tarif 100 sejak Januari, diganti 150 sejak November. Sesudah
               itu baru diketahui bahwa tarif sudah 120 sejak Juni. Pada Juli
               tarifnya 120.
  zona         WIB
  fakta        dicatat 1 Jan 2026
    b       jenis   Barang    berlaku 1 Jan 2026
    f1: b   tarif   100 IDR   berlaku 1 Jan 2026
    f2: b   tarif   150 IDR   berlaku 1 Nov 2026   dicatat 1 Nov 2026   mengganti f1
    f3: b   tarif   120 IDR   berlaku 1 Jun 2026   dicatat 2 Nov 2026   mengganti f1
  tanya        b.tarif_berlaku   T: 15 Jul 2026   D: 20 Des 2026
  hasil        120 IDR

contoh perubahan_juni_tidak_menimpa_november
  macam        hitung
  nama         Tarif November tetap
  penjelasan   Perubahan Juni yang baru diketahui tidak menimpa tarif
               November: pada Desember tarifnya 150, bukan 120 dan 150
               sekaligus.
  zona         WIB
  fakta        sama dengan perubahan_juni_baru_diketahui
  tanya        b.tarif_berlaku   T: 15 Des 2026   D: 20 Des 2026
  hasil        150 IDR

contoh perubahan_juni_sebelum_diketahui
  macam        hitung
  nama         Dibaca sebelum perubahan Juni dicatat
  penjelasan   Per 1 November, perubahan Juni belum diketahui. Tarif Juli
               menurut yang diketahui saat itu masih 100.
  zona         WIB
  fakta        sama dengan perubahan_juni_baru_diketahui
  tanya        b.tarif_berlaku   T: 15 Jul 2026   D: 1 Nov 2026 12.00
  hasil        100 IDR

contoh koreksi_tarif_lama
  macam        hitung
  nama         Tarif Oktober dikoreksi sesudah tarif November dicatat
  penjelasan   Contoh di 01 §2.5 (keputusan 0044). Tarif 100 sejak Oktober,
               diganti 150 sejak November, lalu tarif Oktober dikoreksi
               menjadi 120. Pada November tarifnya 150.
  zona         WIB
  fakta        dicatat 1 Okt 2026
    b       jenis   Barang    berlaku 1 Okt 2026
    f1: b   tarif   100 IDR   berlaku 1 Okt 2026
    f2: b   tarif   150 IDR   berlaku 1 Nov 2026   dicatat 2 Okt 2026   mengganti f1
    f3: b   tarif   120 IDR   berlaku 1 Okt 2026   dicatat 5 Okt 2026   mengoreksi f1
  tanya        b.tarif_berlaku   T: 15 Nov 2026   D: 6 Nov 2026
  hasil        150 IDR

contoh langganan_diakhiri
  macam        hitung
  nama         Pengakhiran di garis waktu
  penjelasan   Langganan sejak Maret, diakhiri sejak Oktober. Pada Oktober
               tidak ada nilai.
  zona         WIB
  fakta        dicatat 1 Mar 2026
    b       jenis       Barang   berlaku 1 Mar 2026
    f1: b   langganan   ya       berlaku 1 Mar 2026
    b       langganan            berlaku 1 Okt 2026   dicatat 1 Okt 2026   mengakhiri f1
  tanya        b.langganan_berlaku   T: 15 Okt 2026   D: 20 Okt 2026
  hasil        kosong
```

## Sifat yang banyak nilainya: setiap nilai sendiri-sendiri

Nomor telepon bisa banyak. Setiap nilai berlaku sampai diganti atau
diakhiri. Koreksi atas sebuah penggantian juga mengganti sasaran
penggantian itu.

```uniti
modul acuan/telepon@v1

konsep Orang
sifat telepon : teks, banyak

berlaku untuk Orang:
  telepon

hitungan Orang.semua_telepon : teks, banyak, tertutup:
  ini.telepon

contoh salah_ketik_nomor_baru
  macam        hitung
  nama         Salah ketik pada nomor pengganti
  penjelasan   Nomor kantor 0811 diganti 0821 sejak November, tetapi
               tertulis 0812. Sesudah dikoreksi, nomornya hanya 0821, dan
               nomor rumah 0855 tetap.
  zona         WIB
  fakta        dicatat 1 Jan 2026
    a       jenis     Orang    berlaku 1 Jan 2026
    f1: a   telepon   "0811"   berlaku 1 Jan 2026
    a       telepon   "0855"   berlaku 1 Jan 2026
    f2: a   telepon   "0812"   berlaku 1 Nov 2026   dicatat 1 Nov 2026   mengganti f1
    a       telepon   "0821"   berlaku 1 Nov 2026   dicatat 2 Nov 2026   mengoreksi f2
  tanya        a.semua_telepon   T: 15 Des 2026   D: 20 Des 2026
  hasil        ["0821", "0855"]
```

## Pemeriksaan per aksi pada waktu yang disentuh

Koreksi yang menggeser tanggal, dan penarikan, juga mengubah keadaan pada
waktu berlaku sasarannya. Waktu itu ikut diperiksa (KONSEP-18, 06 §2.12).
Penarikan seluruh catatan dalam satu aksi diterima, karena KONSEP-6 hanya
berlaku untuk fakta yang menyatakan nilai. Jenis hal yang dirujuk dibaca pada
waktu berlaku fakta yang merujuknya (NILAI-16).

```uniti
modul acuan/stok-dibetulkan@v1

konsep Barang
konsep Penerimaan
konsep Penjualan

sifat barang : rujukan Barang
sifat jumlah : angka (posisi)

berlaku untuk Penerimaan:
  barang       wajib
  jumlah       wajib

berlaku untuk Penjualan:
  barang       wajib
  jumlah       wajib

hitungan Barang.stok : angka (posisi), tertutup:
  jumlah(semua(Penerimaan, p: p.barang = ini), p: p.jumlah)
  − jumlah(semua(Penjualan, j: j.barang = ini), j: j.jumlah)

syarat Barang.stok_tidak_negatif
  label.id     Stok tidak negatif
  arti.id      Stok barang tidak pernah kurang dari nol.
  pesan.id     Stok barang ini menjadi negatif.
  aturan:
    ini.stok ≥ 0

contoh tanggal_penerimaan_digeser
  macam        tolak
  nama         Penerimaan ternyata baru datang 12 Oktober
  penjelasan   Diterima 10 pada 1 Oktober, dijual 8 pada 10 Oktober.
               Ternyata barangnya baru datang 12 Oktober, jadi tanggal
               penerimaan dikoreksi. Penjualan 10 Oktober menjadi tanpa stok,
               walaupun koreksinya berlaku 12 Oktober.
  zona         WIB
  fakta        dicatat 11 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Okt 2026
    f3: e1   jenis    Penerimaan   berlaku 1 Okt 2026
    f2: e1   barang   t4           berlaku 1 Okt 2026
    f1: e1   jumlah   10           berlaku 1 Okt 2026
    j1       jenis    Penjualan    berlaku 10 Okt 2026
    j1       barang   t4           berlaku 10 Okt 2026
    j1       jumlah   8            berlaku 10 Okt 2026
  aksi         dicatat 20 Okt 2026 10.00
    e1   jenis    Penerimaan   berlaku 12 Okt 2026   mengoreksi f3
    e1   barang   t4           berlaku 12 Okt 2026   mengoreksi f2
    e1   jumlah   10           berlaku 12 Okt 2026   mengoreksi f1
  hasil        ditolak oleh stok_tidak_negatif, hal t4, pada 10 Okt 2026

contoh penerimaan_ditarik
  macam        tolak
  nama         Penerimaan yang salah catat ditarik
  penjelasan   Penerimaan 1 Oktober ternyata tidak pernah ada. Sesudah
               ditarik, penjualan 10 Oktober tanpa stok. Penerimaan 15
               Oktober tidak menutupinya: stok pada 10 Oktober tetap −8.
  zona         WIB
  fakta        dicatat 16 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Okt 2026
    f3: e1   jenis    Penerimaan   berlaku 1 Okt 2026
    f2: e1   barang   t4           berlaku 1 Okt 2026
    f1: e1   jumlah   10           berlaku 1 Okt 2026
    j1       jenis    Penjualan    berlaku 10 Okt 2026
    j1       barang   t4           berlaku 10 Okt 2026
    j1       jumlah   8            berlaku 10 Okt 2026
    e2       jenis    Penerimaan   berlaku 15 Okt 2026
    e2       barang   t4           berlaku 15 Okt 2026
    e2       jumlah   10           berlaku 15 Okt 2026
  aksi         dicatat 20 Okt 2026 10.00
    e1   jenis    berlaku 1 Okt 2026   menarik f3
    e1   barang   berlaku 1 Okt 2026   menarik f2
    e1   jumlah   berlaku 1 Okt 2026   menarik f1
  hasil        ditolak oleh stok_tidak_negatif, hal t4, pada 10 Okt 2026

contoh catatan_salah_ditarik_seluruhnya
  macam        terima
  nama         Satu catatan yang salah ditarik seluruhnya
  penjelasan   Penerimaan 15 Oktober dicatat dua kali. Catatan kedua ditarik
               seluruhnya dalam satu aksi: jenis, barang, dan jumlahnya.
               Stok kembali 12.
  zona         WIB
  fakta        dicatat 16 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Okt 2026
    e1       jenis    Penerimaan   berlaku 1 Okt 2026
    e1       barang   t4           berlaku 1 Okt 2026
    e1       jumlah   10           berlaku 1 Okt 2026
    j1       jenis    Penjualan    berlaku 10 Okt 2026
    j1       barang   t4           berlaku 10 Okt 2026
    j1       jumlah   8            berlaku 10 Okt 2026
    e2       jenis    Penerimaan   berlaku 15 Okt 2026
    e2       barang   t4           berlaku 15 Okt 2026
    e2       jumlah   10           berlaku 15 Okt 2026
    f3: e3   jenis    Penerimaan   berlaku 15 Okt 2026
    f2: e3   barang   t4           berlaku 15 Okt 2026
    f1: e3   jumlah   10           berlaku 15 Okt 2026
  aksi         dicatat 20 Okt 2026 10.00
    e3   jenis    berlaku 15 Okt 2026   menarik f3
    e3   barang   berlaku 15 Okt 2026   menarik f2
    e3   jumlah   berlaku 15 Okt 2026   menarik f1
  hasil        diterima
  tanya        t4.stok   T: 16 Okt 2026   D: 20 Okt 2026 12.00
  hasil        12

contoh penggantian_tidak_membaca_masa_lalu
  macam        terima
  nama         Jumlah diganti, padahal catatan awalnya tidak lengkap
  penjelasan   Penerimaan e1 dicatat dengan jumlah sejak 1 Oktober, tetapi
               barangnya baru dicatat sejak 3 Oktober. Jumlahnya diganti
               sejak 20 Oktober. Penggantian tidak mengubah keadaan pada
               1 Oktober, jadi waktu itu tidak diperiksa.
  zona         WIB
  fakta        dicatat 5 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Okt 2026
    e1       jenis    Penerimaan   berlaku 1 Okt 2026
    f1: e1   jumlah   10           berlaku 1 Okt 2026
    e1       barang   t4           berlaku 3 Okt 2026
  aksi         dicatat 20 Okt 2026 10.00
    e1   jumlah   12   berlaku 20 Okt 2026   mengganti f1
  hasil        diterima

contoh rujukan_ke_barang_yang_belum_ada
  macam        tolak
  nama         Penjualan mundur ke barang yang belum terdaftar
  penjelasan   Barang t5 baru terdaftar sejak 20 Oktober. Penjualan yang
               berlaku 15 Oktober tidak bisa merujuknya, karena pada 15
               Oktober t5 belum tergolong Barang.
  zona         WIB
  fakta        dicatat 20 Okt 2026 09.00
    t5       jenis    Barang       berlaku 20 Okt 2026
    e5       jenis    Penerimaan   berlaku 20 Okt 2026
    e5       barang   t5           berlaku 20 Okt 2026
    e5       jumlah   10           berlaku 20 Okt 2026
  aksi         dicatat 21 Okt 2026 10.00
    j5       jenis    Penjualan    berlaku 15 Okt 2026
    j5       barang   t5           berlaku 15 Okt 2026
    j5       jumlah   2            berlaku 15 Okt 2026
  hasil        ditolak oleh NILAI-16, hal j5, pada 15 Okt 2026

contoh rujukan_sesudah_barang_ada
  macam        terima
  nama         Penjualan sesudah barang terdaftar
  penjelasan   Penjualan yang sama, berlaku 21 Oktober, diterima.
  zona         WIB
  fakta        sama dengan rujukan_ke_barang_yang_belum_ada
  aksi         dicatat 21 Okt 2026 10.00
    j5       jenis    Penjualan    berlaku 21 Okt 2026
    j5       barang   t5           berlaku 21 Okt 2026
    j5       jumlah   2            berlaku 21 Okt 2026
  hasil        diterima
```
