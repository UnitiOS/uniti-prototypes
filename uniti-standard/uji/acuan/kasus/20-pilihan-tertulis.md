# Pilihan penghitung acuan yang kini tertulis

Tahap 7, uji singkat 7.3 ([`uji/03-uji-singkat.md`](../../03-uji-singkat.md)),
untuk penghalang P5 sampai P10. Sebelumnya, pilihan ini hanya ada di program;
kini tertulis di dokumen bentuk
([`keputusan/0054`](../../../keputusan/0054-pilihan-acuan-ke-teks.md)).
P7 untuk sumbangan dan P9 diuji di `operasi/uji_hitung.py`, karena hasilnya
tidak bisa ditulis sebagai contoh.

## Bulan kalender (P5, P6)

`selisih(a, b, bulan)` adalah *n* terbesar sehingga `a + n bulan` tidak lewat
dari `b`. Potongan `deret` dihitung dari awal rentang, dan potongan terakhir
berhenti di akhir rentang.

```uniti
modul acuan/bulan@v1

konsep Kontrak
sifat mulai : tanggal
sifat selesai : tanggal

berlaku untuk Kontrak:
  mulai
  selesai

hitungan Kontrak.lama_bulan : angka (lama_waktu, posisi), tertutup:
  selisih(ini.mulai, ini.selesai, bulan)

hitungan Kontrak.potongan_terakhir : angka (lama_waktu, posisi), tertutup:
  lama(lipat(deret(rentang(ini.mulai, ini.selesai), langkah: 1 bulan),
             awal: rentang(ini.mulai, ini.mulai),
             langkah: (s, p): p),
       hari)

contoh akhir_bulan_ke_akhir_bulan
  macam        hitung
  nama         31 Januari sampai 28 Februari
  penjelasan   31 Januari ditambah satu bulan jatuh pada 28 Februari, jadi
               selisihnya satu bulan.
  fakta        dicatat 1 Jan 2026
    k1   jenis     Kontrak       berlaku 1 Jan 2026
    k1   mulai     31 Jan 2026   berlaku 1 Jan 2026
    k1   selesai   28 Feb 2026   berlaku 1 Jan 2026
  tanya        k1.lama_bulan   T: 1 Mar 2026   D: 1 Mar 2026
  hasil        1 bulan

contoh pertengahan_bulan
  macam        hitung
  nama         15 Januari sampai 15 Maret
  penjelasan   Dua bulan, walaupun hanya Februari yang utuh di dalamnya.
  fakta        dicatat 1 Jan 2026
    k1   jenis     Kontrak       berlaku 1 Jan 2026
    k1   mulai     15 Jan 2026   berlaku 1 Jan 2026
    k1   selesai   15 Mar 2026   berlaku 1 Jan 2026
  tanya        k1.lama_bulan   T: 1 Apr 2026   D: 1 Apr 2026
  hasil        2 bulan

contoh belum_sebulan
  macam        hitung
  nama         31 Januari sampai 27 Februari
  penjelasan   Belum sampai 31 Januari ditambah satu bulan.
  fakta        dicatat 1 Jan 2026
    k1   jenis     Kontrak       berlaku 1 Jan 2026
    k1   mulai     31 Jan 2026   berlaku 1 Jan 2026
    k1   selesai   27 Feb 2026   berlaku 1 Jan 2026
  tanya        k1.lama_bulan   T: 1 Mar 2026   D: 1 Mar 2026
  hasil        0 bulan

contoh dua_bulan_dari_akhir_bulan
  macam        hitung
  nama         31 Januari sampai 29 Maret
  penjelasan   31 Januari + 2 bulan jatuh pada 31 Maret, langsung dari
               31 Januari, dan itu lewat dari 29 Maret. Jadi selisihnya
               1 bulan. Bila digeser sebulan demi sebulan, 28 Februari + 1
               bulan = 28 Maret, dan hasilnya akan 2 bulan.
  fakta        dicatat 1 Jan 2026
    k1   jenis     Kontrak       berlaku 1 Jan 2026
    k1   mulai     31 Jan 2026   berlaku 1 Jan 2026
    k1   selesai   29 Mar 2026   berlaku 1 Jan 2026
  tanya        k1.lama_bulan   T: 1 Apr 2026   D: 1 Apr 2026
  hasil        1 bulan

contoh mundur_seperti_cermin
  macam        hitung
  nama         31 Maret mundur ke 29 Maret
  penjelasan   Dihitung seperti dari 29 Maret ke 31 Maret, lalu dibuat
               negatif. Belum sebulan utuh, jadi 0 bulan, bukan −1 bulan.
  fakta        dicatat 1 Jan 2026
    k1   jenis     Kontrak       berlaku 1 Jan 2026
    k1   mulai     31 Mar 2026   berlaku 1 Jan 2026
    k1   selesai   29 Mar 2026   berlaku 1 Jan 2026
  tanya        k1.lama_bulan   T: 1 Apr 2026   D: 1 Apr 2026
  hasil        0 bulan

contoh deret_dari_awal_rentang
  macam        hitung
  nama         Potongan bulanan dari 31 Januari
  penjelasan   Potongannya mulai 31 Januari, 28 Februari, dan 31 Maret,
               semuanya dihitung dari 31 Januari. Potongan terakhir berhenti
               di 15 April: 15 hari. Bila dihitung dari potongan sebelumnya,
               potongan ketiga mulai 28 Maret.
  fakta        dicatat 1 Jan 2026
    k1   jenis     Kontrak       berlaku 1 Jan 2026
    k1   mulai     31 Jan 2026   berlaku 1 Jan 2026
    k1   selesai   15 Apr 2026   berlaku 1 Jan 2026
  tanya        k1.potongan_terakhir   T: 1 Mei 2026   D: 1 Mei 2026
  hasil        15 hari
```

## Pemecah seri untuk hal dengan dua jenis (P7)

Hal dengan dua jenis memakai fakta jenis yang paling awal, apa pun konsep yang
ditanya.

```uniti
modul acuan/dua-jenis@v1

konsep Laporan
konsep Pemasok
konsep Pelanggan
sifat nomor : angka (posisi)

berlaku untuk Pemasok:
  nomor

berlaku untuk Pelanggan:
  nomor

hitungan Laporan.urutan_pelanggan : angka (posisi), tertutup:
  lipat(semua(Pelanggan), urut: p: 0, awal: 0, langkah: (s, p): s × 10 + p.nomor)

contoh pelanggan_yang_juga_pemasok
  macam        hitung
  nama         Pelanggan yang lebih dulu menjadi pemasok
  penjelasan   x pemasok sejak Januari dan pelanggan sejak Maret. y pelanggan
               sejak Februari. Urutannya menurut fakta jenis yang paling
               awal: x (Januari), lalu y (Februari). Hasilnya 1, lalu 12.
  fakta        dicatat 1 Jan 2026
    lap   jenis   Laporan     berlaku 1 Jan 2026
    x     jenis   Pemasok     berlaku 1 Jan 2026
    x     jenis   Pelanggan   berlaku 1 Mar 2026
    x     nomor   1           berlaku 1 Jan 2026
    y     jenis   Pelanggan   berlaku 1 Feb 2026
    y     nomor   2           berlaku 1 Feb 2026
  tanya        lap.urutan_pelanggan   T: 1 Apr 2026   D: 1 Apr 2026
  hasil        12
```

## Sifat yang banyak nilainya (P8)

Sifat hitungan yang banyak nilainya menghasilkan kumpulan. Tanpa nilai,
hasilnya kumpulan tanpa anggota, bukan kosong. Karena itu `ada(…)` atas sifat
yang banyak nilainya selalu ya, dan yang dipakai adalah `banyaknya(…)`.

```uniti
modul acuan/banyak@v1

konsep Orang
sifat telepon : teks, banyak

berlaku untuk Orang:
  telepon

hitungan Orang.semua_telepon : teks, banyak, tertutup:
  ini.telepon

hitungan Orang.ada_telepon : ya_tidak, tertutup:
  ada(ini.telepon)

hitungan Orang.punya_telepon : ya_tidak, tertutup:
  banyaknya(ini.telepon) > 0

contoh tanpa_telepon
  macam        hitung
  nama         Orang tanpa telepon
  penjelasan   Belum ada nomor yang dicatat. Hasilnya kumpulan tanpa
               anggota.
  fakta        dicatat 1 Jan 2026
    a   jenis   Orang   berlaku 1 Jan 2026
  tanya        a.semua_telepon   T: 1 Feb 2026   D: 1 Feb 2026
  hasil        []

contoh ada_atas_kumpulan_tanpa_anggota
  macam        hitung
  nama         ada(…) atas kumpulan tanpa anggota
  penjelasan   Kumpulan tanpa anggota bukan kosong, jadi ada(…) bernilai ya.
  fakta        sama dengan tanpa_telepon
  tanya        a.ada_telepon   T: 1 Feb 2026   D: 1 Feb 2026
  hasil        ya

contoh banyaknya_untuk_memeriksa
  macam        hitung
  nama         banyaknya(…) untuk memeriksa ada tidaknya nilai
  penjelasan   Yang dipakai untuk memeriksa adalah banyaknya.
  fakta        sama dengan tanpa_telepon
  tanya        a.punya_telepon   T: 1 Feb 2026   D: 1 Feb 2026
  hasil        tidak
```

## Syarat yang hasilnya kosong (P10)

Syarat yang hasilnya kosong diperlakukan seperti tidak dapat dihitung: tidak
terpenuhi, dengan macam alasan nilai kosong.

```uniti
modul acuan/syarat-kosong@v1

konsep Pembelian
sifat total : angka (uang, bertambah)
sifat dicek : ya_tidak

berlaku untuk Pembelian:
  total        wajib
  dicek

syarat Pembelian.sudah_dicek
  label.id     Sudah dicek
  arti.id      Setiap pembelian sudah dicek.
  pesan.id     Pembelian ini belum dicek.
  aturan:
    ini.dicek

contoh pembelian_tanpa_tanda_cek
  macam        tolak
  nama         Pembelian tanpa tanda cek
  penjelasan   dicek tidak wajib, tetapi syaratnya membacanya. Tanpa nilai,
               hasilnya kosong, dan aksi ditolak.
  fakta        dicatat 1 Okt 2026
  aksi         dicatat 2 Okt 2026 09.00
    b1   jenis   Pembelian   berlaku 2 Okt 2026
    b1   total   500 IDR     berlaku 2 Okt 2026
  hasil        ditolak oleh sudah_dicek, hal b1

contoh pembelian_dengan_tanda_cek
  macam        terima
  nama         Pembelian yang sudah dicek
  penjelasan   Dengan dicek ya, syaratnya terpenuhi.
  fakta        dicatat 1 Okt 2026
  aksi         dicatat 2 Okt 2026 09.00
    b1   jenis   Pembelian   berlaku 2 Okt 2026
    b1   total   500 IDR     berlaku 2 Okt 2026
    b1   dicek   ya          berlaku 2 Okt 2026
  hasil        diterima
```
