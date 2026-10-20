# Perubahan antarversi

Tahap 5, uji U1 sampai U3 ([`uji/02-lintas-domain.md`](../../02-lintas-domain.md)):
`07-perubahan`, dan kontrak antarversi dan antarmodul di `08` §2.7 dan §2.8.

Contoh punya alamat (02 §2.1), dan setiap alamat sebuah versi tetap ada di
versi berikutnya (UBAH-6). Jadi versi baru memuat semua contoh versi lama,
dan menjalankan contoh versi baru sama dengan menjalankan contoh lama dengan
aturan baru. Jenis perubahan antara dua versi dihitung `program/versi.py`,
dan diuji di `operasi/uji_versi.py`.

## U1. Versi baru menambah sifat

Seperti 07 §4: Rudi membekukan versi 2 yang menambah sifat "tanggal kembali
yang dijanjikan". Mesin menghitung satu **tambah**. Contoh versi 1 ikut di
versi 2 tanpa berubah, dan tetap lulus.

```uniti
modul rudi/penyewaan@v1

konsep Barang
konsep Sewa

sifat barang : rujukan Barang
sifat mulai : tanggal
sifat selesai : tanggal
sifat tarif_harian : angka (uang/lama_waktu, posisi)

berlaku untuk Barang:
  tarif_harian wajib

berlaku untuk Sewa:
  barang       wajib
  mulai        wajib
  selesai      wajib

hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup:
  ini.barang.tarif_harian × lama(rentang(ini.mulai, ini.selesai), hari)

contoh sewa_tiga_malam
  macam        hitung
  nama         Sewa tiga malam
  penjelasan   50.000 sehari, dari 6 sampai 9 Oktober: 150.000.
  zona         WIB
  fakta        dicatat 6 Okt 2026 10.00
    tenda  jenis         Barang           berlaku 1 Okt 2026
    tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    r1     jenis         Sewa             berlaku 6 Okt 2026
    r1     barang        tenda            berlaku 6 Okt 2026
    r1     mulai         6 Okt 2026       berlaku 6 Okt 2026
    r1     selesai       9 Okt 2026       berlaku 6 Okt 2026
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 6 Okt 2026 12.00
  hasil        150.000 IDR

modul rudi/penyewaan@v2

konsep Barang
konsep Sewa

sifat barang : rujukan Barang
sifat mulai : tanggal
sifat selesai : tanggal
sifat tarif_harian : angka (uang/lama_waktu, posisi)
sifat kembali_dijanjikan : tanggal

berlaku untuk Barang:
  tarif_harian wajib

berlaku untuk Sewa:
  barang       wajib
  mulai        wajib
  selesai      wajib
  kembali_dijanjikan

hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup:
  ini.barang.tarif_harian × lama(rentang(ini.mulai, ini.selesai), hari)

contoh sewa_tiga_malam
  macam        hitung
  nama         Sewa tiga malam
  penjelasan   50.000 sehari, dari 6 sampai 9 Oktober: 150.000.
  zona         WIB
  fakta        dicatat 6 Okt 2026 10.00
    tenda  jenis         Barang           berlaku 1 Okt 2026
    tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    r1     jenis         Sewa             berlaku 6 Okt 2026
    r1     barang        tenda            berlaku 6 Okt 2026
    r1     mulai         6 Okt 2026       berlaku 6 Okt 2026
    r1     selesai       9 Okt 2026       berlaku 6 Okt 2026
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 6 Okt 2026 12.00
  hasil        150.000 IDR
```

## U2. Pemakai terikat versi persis

Toko Kemah Ceria memakai versi 1, dan tidak ada yang berubah baginya karena
versi 2 ada (UBAH-15). Saat toko membekukan versi yang memakai versi 2,
contohnya dijalankan lagi dengan versi 2 (BUKTI-24). Sewa lama tetap terbaca,
dengan sifat baru yang kosong (07 §4).

```uniti
modul kemah-ceria/toko@v1
  pakai rudi/penyewaan@v1

contoh sewa_akhir_pekan
  macam        hitung
  nama         Sewa akhir pekan
  penjelasan   Kompor 30.000 sehari, dari Jumat 16 sampai Minggu 18 Oktober:
               dua hari, 60.000.
  zona         WIB
  fakta        dicatat 16 Okt 2026 08.00
    kompor  jenis         Barang           berlaku 1 Okt 2026
    kompor  tarif_harian  30.000 IDR/hari  berlaku 1 Okt 2026
    s1      jenis         Sewa             berlaku 16 Okt 2026
    s1      barang        kompor           berlaku 16 Okt 2026
    s1      mulai         16 Okt 2026      berlaku 16 Okt 2026
    s1      selesai       18 Okt 2026      berlaku 16 Okt 2026
  tanya        s1.total_bayar   T: 16 Okt 2026   D: 16 Okt 2026 12.00
  hasil        60.000 IDR

modul kemah-ceria/toko@v2
  pakai rudi/penyewaan@v2

contoh sewa_akhir_pekan
  macam        hitung
  nama         Sewa akhir pekan
  penjelasan   Kompor 30.000 sehari, dari Jumat 16 sampai Minggu 18 Oktober:
               dua hari, 60.000.
  zona         WIB
  fakta        dicatat 16 Okt 2026 08.00
    kompor  jenis         Barang           berlaku 1 Okt 2026
    kompor  tarif_harian  30.000 IDR/hari  berlaku 1 Okt 2026
    s1      jenis         Sewa             berlaku 16 Okt 2026
    s1      barang        kompor           berlaku 16 Okt 2026
    s1      mulai         16 Okt 2026      berlaku 16 Okt 2026
    s1      selesai       18 Okt 2026      berlaku 16 Okt 2026
  tanya        s1.total_bayar   T: 16 Okt 2026   D: 16 Okt 2026 12.00
  hasil        60.000 IDR

contoh janji_kembali_sewa_lama
  macam        hitung
  nama         Sewa lama tanpa tanggal kembali yang dijanjikan
  penjelasan   Sewa dicatat sebelum sifat itu ada. Faktanya tetap terbaca,
               dan sifat barunya kosong.
  zona         WIB
  fakta        sama dengan sewa_akhir_pekan
  tanya        s1.kembali_dijanjikan   T: 16 Okt 2026   D: 16 Okt 2026 12.00
  hasil        kosong
```

## U3. Perilaku berubah

Seperti 08 §2.7: kamus versi 4 mengubah penerima sisa penyusutan dari bulan
terakhir menjadi bulan pertama. Contoh lama "akumulasi per 31 Maret 999.999"
gagal, karena hasil barunya 1.000.011. Pemilik kamus menandainya diganti
dengan alasan, dan menambah contoh baru. Contoh lain yang tidak terpengaruh
tetap lulus.

```uniti
modul uniti/penyusutan@v3
  pakai uniti/hitung@v0

konsep Aset

sifat harga : angka (uang, posisi)
sifat umur : angka (lama_waktu, posisi)
sifat mulai_pakai : tanggal

berlaku untuk Aset:
  harga        wajib
  umur         wajib
  mulai_pakai  wajib

bantu Aset.penyusutan : kumpulan:
  bagi_habis(ini.harga,
             tiap(deret(rentang(ini.mulai_pakai, ini.mulai_pakai + ini.umur), langkah: 1 bulan),
                  b: {anggota: b, bobot: 1}),
             1 IDR, ke_akhir)

hitungan Aset.akumulasi_penyusutan : angka (uang, posisi), tertutup:
  jumlah(ini.penyusutan, p: jika p.anggota.mulai ≤ T maka p.bagian selain itu 0 IDR)

hitungan Aset.penyusutan_bulan_ini : angka (uang, bertambah), tertutup:
  jumlah(ini.penyusutan, p: jika T dalam p.anggota maka p.bagian selain itu 0 IDR)

contoh akumulasi_maret
  macam        hitung
  nama         Akumulasi penyusutan per 31 Maret
  penjelasan   12.000.000 ÷ 36 = 333.333 sebulan, sisanya ke bulan
               terakhir. Tiga bulan: 999.999.
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    a1   jenis        Aset             berlaku 1 Jan 2026
    a1   harga        12.000.000 IDR   berlaku 1 Jan 2026
    a1   umur         36 bulan         berlaku 1 Jan 2026
    a1   mulai_pakai  1 Jan 2026       berlaku 1 Jan 2026
  tanya        a1.akumulasi_penyusutan   T: 31 Mar 2026   D: 31 Mar 2026
  hasil        999.999 IDR

contoh penyusutan_februari
  macam        hitung
  nama         Penyusutan bulan kedua
  penjelasan   Bulan kedua tidak menerima sisa: 333.333.
  zona         WIB
  fakta        sama dengan akumulasi_maret
  tanya        a1.penyusutan_bulan_ini   T: 15 Feb 2026   D: 15 Feb 2026
  hasil        333.333 IDR

modul uniti/penyusutan@v4
  pakai uniti/hitung@v0

konsep Aset

sifat harga : angka (uang, posisi)
sifat umur : angka (lama_waktu, posisi)
sifat mulai_pakai : tanggal

berlaku untuk Aset:
  harga        wajib
  umur         wajib
  mulai_pakai  wajib

bantu Aset.penyusutan : kumpulan:
  bagi_habis(ini.harga,
             tiap(deret(rentang(ini.mulai_pakai, ini.mulai_pakai + ini.umur), langkah: 1 bulan),
                  b: {anggota: b, bobot: 1}),
             1 IDR, ke_awal)

hitungan Aset.akumulasi_penyusutan : angka (uang, posisi), tertutup:
  jumlah(ini.penyusutan, p: jika p.anggota.mulai ≤ T maka p.bagian selain itu 0 IDR)

hitungan Aset.penyusutan_bulan_ini : angka (uang, bertambah), tertutup:
  jumlah(ini.penyusutan, p: jika T dalam p.anggota maka p.bagian selain itu 0 IDR)

contoh akumulasi_maret
  macam        hitung
  nama         Akumulasi penyusutan per 31 Maret
  penjelasan   12.000.000 ÷ 36 = 333.333 sebulan, sisanya ke bulan
               terakhir. Tiga bulan: 999.999.
  status       diganti
  alasan       Mengikuti kebijakan baru: sisa ke bulan pertama.
  pengganti    akumulasi_maret_sisa_di_awal
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    a1   jenis        Aset             berlaku 1 Jan 2026
    a1   harga        12.000.000 IDR   berlaku 1 Jan 2026
    a1   umur         36 bulan         berlaku 1 Jan 2026
    a1   mulai_pakai  1 Jan 2026       berlaku 1 Jan 2026
  tanya        a1.akumulasi_penyusutan   T: 31 Mar 2026   D: 31 Mar 2026
  hasil        999.999 IDR

contoh penyusutan_februari
  macam        hitung
  nama         Penyusutan bulan kedua
  penjelasan   Bulan kedua tidak menerima sisa: 333.333.
  zona         WIB
  fakta        sama dengan akumulasi_maret
  tanya        a1.penyusutan_bulan_ini   T: 15 Feb 2026   D: 15 Feb 2026
  hasil        333.333 IDR

contoh akumulasi_maret_sisa_di_awal
  macam        hitung
  nama         Akumulasi per 31 Maret, sisa di bulan pertama
  penjelasan   Bulan pertama 12.000.000 − 35 × 333.333 = 333.345. Tiga bulan:
               333.345 + 2 × 333.333 = 1.000.011.
  zona         WIB
  fakta        sama dengan akumulasi_maret
  tanya        a1.akumulasi_penyusutan   T: 31 Mar 2026   D: 31 Mar 2026
  hasil        1.000.011 IDR
```
