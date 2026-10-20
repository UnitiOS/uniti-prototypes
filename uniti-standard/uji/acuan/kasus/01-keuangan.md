# Keuangan dan akuntansi

Kasus K1 sampai K6 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.A), ditulis dalam notasi acuan dengan inti dan pustaka hitung. Setiap kasus
punya modulnya sendiri, `kertas/‹kasus›@v1`. Hasil yang diharapkan diambil dari
uji kertas, bukan dari keluaran penghitung (BUKTI-12).

## K1. Saldo kas, dibaca pada dua waktu

Penerimaan dan pengeluaran memakai dua sifat, karena arahnya berbeda dan arah
ditulis di kartu sifat. Di uji kertas keduanya bernama `jumlah`.

```uniti
modul kertas/k1@v1

konsep Kas
konsep Penerimaan
konsep Pengeluaran

sifat kas : rujukan Kas
sifat masuk : angka (uang, bertambah)
sifat keluar : angka (uang, berkurang)

berlaku untuk Penerimaan:
  kas          wajib
  masuk        wajib

berlaku untuk Pengeluaran:
  kas          wajib
  keluar       wajib

hitungan Kas.saldo : angka (uang, posisi), tertutup:
  jumlah(semua(Penerimaan, p: p.kas = ini), p: p.masuk)
  − jumlah(semua(Pengeluaran, k: k.kas = ini), k: k.keluar)

contoh saldo_menurut_catatan_7_okt
  macam        hitung
  nama         Saldo 6 Oktober menurut catatan 7 Oktober
  penjelasan   Pengeluaran 3 Oktober baru dicatat 8 Oktober, jadi pada
               7 Oktober belum diketahui: 5.000.000 + 750.000 = 5.750.000.
  zona         WIB
  fakta
    kas_utama  jenis   Kas             berlaku 1 Okt 2026   dicatat 1 Okt 2026 08.00
    m1         jenis   Penerimaan      berlaku 1 Okt 2026   dicatat 1 Okt 2026 17.00
    m1         kas     kas_utama       berlaku 1 Okt 2026   dicatat 1 Okt 2026 17.00
    m1         masuk   5.000.000 IDR   berlaku 1 Okt 2026   dicatat 1 Okt 2026 17.00
    k1         jenis   Pengeluaran     berlaku 3 Okt 2026   dicatat 8 Okt 2026 10.00
    k1         kas     kas_utama       berlaku 3 Okt 2026   dicatat 8 Okt 2026 10.00
    k1         keluar  1.200.000 IDR   berlaku 3 Okt 2026   dicatat 8 Okt 2026 10.00
    m2         jenis   Penerimaan      berlaku 5 Okt 2026   dicatat 5 Okt 2026 17.00
    m2         kas     kas_utama       berlaku 5 Okt 2026   dicatat 5 Okt 2026 17.00
    m2         masuk   750.000 IDR     berlaku 5 Okt 2026   dicatat 5 Okt 2026 17.00
    k2         jenis   Pengeluaran     berlaku 9 Okt 2026   dicatat 9 Okt 2026 17.00
    k2         kas     kas_utama       berlaku 9 Okt 2026   dicatat 9 Okt 2026 17.00
    k2         keluar  300.000 IDR     berlaku 9 Okt 2026   dicatat 9 Okt 2026 17.00
  tanya        kas_utama.saldo   T: 6 Okt 2026   D: 7 Okt 2026 12.00
  hasil        5.750.000 IDR

contoh saldo_menurut_catatan_8_okt
  macam        hitung
  nama         Saldo 6 Oktober menurut catatan 8 Oktober
  penjelasan   Sesudah pengeluaran 3 Oktober dicatat, saldo pada hari yang
               sama berubah: 5.750.000 − 1.200.000 = 4.550.000.
  zona         WIB
  fakta        sama dengan saldo_menurut_catatan_7_okt
  tanya        kas_utama.saldo   T: 6 Okt 2026   D: 8 Okt 2026 12.00
  hasil        4.550.000 IDR

contoh saldo_10_okt
  macam        hitung
  nama         Saldo 10 Oktober
  penjelasan   Semua kejadian sudah terjadi dan dicatat: 5.000.000 − 1.200.000
               + 750.000 − 300.000 = 4.250.000.
  zona         WIB
  fakta        sama dengan saldo_menurut_catatan_7_okt
  tanya        kas_utama.saldo   T: 10 Okt 2026   D: 10 Okt 2026 12.00
  hasil        4.250.000 IDR
```

## K2. Pendapatan dalam rupiah dari beberapa mata uang

Seperti di uji kertas, kurs dipilih dengan `k.dari = satuan(p.harga)`. Mata
uang asal dan tujuan sebuah kurs adalah pilihan dari daftar kode satuan
`uniti/satuan/Satuan` ([`isi/daftar-kode.md`](../../../isi/daftar-kode.md)).
Nilai kurs bersatuan mata uang tujuan per mata uang asal, misalnya
16.200 IDR/USD. Mata uang diubah dengan `ubah_uang` dari pustaka hitung, yang
hanya membaca kurs bila mata uangnya berbeda.

```uniti
modul kertas/k2@v1
  pakai uniti/hitung@v1
  pakai uniti/satuan@v1

konsep Organisasi
konsep Penjualan
konsep Kurs

sifat tanggal : tanggal
sifat harga : angka (uang, bertambah)
sifat dari : pilihan Satuan
sifat ke : pilihan Satuan
sifat nilai : angka (uang/uang, posisi)

berlaku untuk Penjualan:
  tanggal      wajib
  harga        wajib

berlaku untuk Kurs:
  dari         wajib
  ke           wajib
  nilai        wajib

bantu Penjualan.kurs : rujukan Kurs:
  satu(semua(Kurs, k: k.dari = satuan(ini.harga) dan k.ke = IDR))

bantu Penjualan.dalam_rupiah : angka:
  ubah_uang(ini.harga, IDR, pada(ini.tanggal, ini.kurs.nilai))

hitungan Organisasi.pendapatan(periode) : angka (uang, bertambah), tertutup:
  jumlah(semua(Penjualan, p: p.tanggal dalam periode), p: p.dalam_rupiah)

contoh pendapatan_oktober
  macam        hitung
  nama         Pendapatan Oktober dalam rupiah
  penjelasan   100 × 16.200 + 50 × 16.300 + 1.000.000 = 3.435.000. Kurs
               diganti 16.300 sejak 5 Oktober, dan penjualan rupiah tidak
               memerlukan kurs.
  zona         WIB
  fakta        dicatat 31 Okt 2026 18.00
    org      jenis      Organisasi     berlaku 1 Sep 2026
    usd      jenis      Kurs           berlaku 1 Okt 2026
    usd      dari       USD                berlaku 1 Okt 2026
    usd      ke         IDR                berlaku 1 Okt 2026
    f1: usd  nilai      16.200 IDR/USD     berlaku 1 Okt 2026
    f2: usd  nilai      16.300 IDR/USD     berlaku 5 Okt 2026   mengganti f1
    p1       jenis      Penjualan      berlaku 3 Okt 2026
    p1       tanggal    3 Okt 2026     berlaku 3 Okt 2026
    p1       harga      100 USD        berlaku 3 Okt 2026
    p2       jenis      Penjualan      berlaku 7 Okt 2026
    p2       tanggal    7 Okt 2026     berlaku 7 Okt 2026
    p2       harga      50 USD         berlaku 7 Okt 2026
    p3       jenis      Penjualan      berlaku 8 Okt 2026
    p3       tanggal    8 Okt 2026     berlaku 8 Okt 2026
    p3       harga      1.000.000 IDR  berlaku 8 Okt 2026
    p4       jenis      Penjualan      berlaku 30 Sep 2026
    p4       tanggal    30 Sep 2026    berlaku 30 Sep 2026
    p4       harga      10 USD         berlaku 30 Sep 2026
  tanya        org.pendapatan(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 1 Nov 2026
  hasil        3.435.000 IDR

contoh pendapatan_september
  macam        hitung
  nama         Pendapatan September belum bisa dihitung
  penjelasan   Penjualan 30 September 10 USD, padahal kurs baru ada sejak
               1 Oktober. Hasilnya tidak dapat dihitung karena kursnya bukan
               satu, bukan 0.
  zona         WIB
  fakta        sama dengan pendapatan_oktober
  tanya        org.pendapatan(rentang(1 Sep 2026, 1 Okt 2026))   T: 30 Sep 2026   D: 1 Nov 2026
  hasil        tidak dapat dihitung: bukan satu
```

## K3. Jurnal harus seimbang

Di uji kertas setiap baris punya debit dan kredit. Baris yang hanya punya
salah satunya membuat yang lain kosong, dan kosong yang dijumlahkan tidak dapat
dihitung (06 §2.9), sehingga setiap jurnal akan ditolak. Di sini setiap baris
punya sisi dan jumlah.

```uniti
modul kertas/k3@v1

konsep Jurnal
konsep BarisJurnal

daftar Sisi, tertutup
  pilihan:
    debit
    kredit

sifat jurnal : rujukan Jurnal
sifat sisi : pilihan Sisi
sifat jumlah : angka (uang, bertambah)

berlaku untuk BarisJurnal:
  jurnal       wajib
  sisi         wajib
  jumlah       wajib

syarat Jurnal.seimbang:
  jumlah(semua(BarisJurnal, b: b.jurnal = ini dan b.sisi = debit), b: b.jumlah)
  = jumlah(semua(BarisJurnal, b: b.jurnal = ini dan b.sisi = kredit), b: b.jumlah)

contoh jurnal_seimbang
  macam        terima
  nama         Jurnal penjualan dengan PPN
  penjelasan   Debit kas 1.110.000; kredit pendapatan 1.000.000 dan PPN
               110.000. Debit dan kredit sama.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
  aksi         dicatat 5 Okt 2026 10.00
    j1   jenis    Jurnal          berlaku 5 Okt 2026
    b1   jenis    BarisJurnal     berlaku 5 Okt 2026
    b1   jurnal   j1              berlaku 5 Okt 2026
    b1   sisi     debit           berlaku 5 Okt 2026
    b1   jumlah   1.110.000 IDR   berlaku 5 Okt 2026
    b2   jenis    BarisJurnal     berlaku 5 Okt 2026
    b2   jurnal   j1              berlaku 5 Okt 2026
    b2   sisi     kredit          berlaku 5 Okt 2026
    b2   jumlah   1.000.000 IDR   berlaku 5 Okt 2026
    b3   jenis    BarisJurnal     berlaku 5 Okt 2026
    b3   jurnal   j1              berlaku 5 Okt 2026
    b3   sisi     kredit          berlaku 5 Okt 2026
    b3   jumlah   110.000 IDR     berlaku 5 Okt 2026
  hasil        diterima

contoh jurnal_tidak_seimbang
  macam        tolak
  nama         PPN salah ketik
  penjelasan   PPN ditulis 100.000, sehingga kredit 1.100.000 dan debit
               1.110.000.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
  aksi         dicatat 5 Okt 2026 10.00
    j1   jenis    Jurnal          berlaku 5 Okt 2026
    b1   jenis    BarisJurnal     berlaku 5 Okt 2026
    b1   jurnal   j1              berlaku 5 Okt 2026
    b1   sisi     debit           berlaku 5 Okt 2026
    b1   jumlah   1.110.000 IDR   berlaku 5 Okt 2026
    b2   jenis    BarisJurnal     berlaku 5 Okt 2026
    b2   jurnal   j1              berlaku 5 Okt 2026
    b2   sisi     kredit          berlaku 5 Okt 2026
    b2   jumlah   1.000.000 IDR   berlaku 5 Okt 2026
    b3   jenis    BarisJurnal     berlaku 5 Okt 2026
    b3   jurnal   j1              berlaku 5 Okt 2026
    b3   sisi     kredit          berlaku 5 Okt 2026
    b3   jumlah   100.000 IDR     berlaku 5 Okt 2026
  hasil        ditolak oleh seimbang, hal j1
```

## K4. Penyusutan garis lurus

`bagi_habis` dari pustaka menerima daftar rekaman `{anggota, bobot}`. Di sini
anggotanya bulan-bulan dari `deret`, masing-masing berbobot 1, dan sisanya ke
bulan terakhir.

```uniti
modul kertas/k4@v1
  pakai uniti/hitung@v1

konsep Aset

sifat harga : angka (uang, posisi)
sifat nilai_sisa : angka (uang, posisi)
sifat umur : angka (lama_waktu, posisi)
sifat mulai_pakai : tanggal

berlaku untuk Aset:
  harga        wajib
  nilai_sisa   wajib
  umur         wajib
  mulai_pakai  wajib

bantu Aset.penyusutan : kumpulan:
  bagi_habis(ini.harga − ini.nilai_sisa,
             tiap(deret(rentang(ini.mulai_pakai, ini.mulai_pakai + ini.umur), langkah: 1 bulan),
                  b: {anggota: b, bobot: 1}),
             1 IDR, ke_akhir)

hitungan Aset.penyusutan_bulan_ini : angka (uang, bertambah), tertutup:
  jumlah(ini.penyusutan, p: jika T dalam p.anggota maka p.bagian selain itu 0 IDR)

hitungan Aset.akumulasi_penyusutan : angka (uang, posisi), tertutup:
  jumlah(ini.penyusutan, p: jika p.anggota.mulai ≤ T maka p.bagian selain itu 0 IDR)

hitungan Aset.nilai_buku : angka (uang, posisi), tertutup:
  ini.harga − ini.akumulasi_penyusutan

contoh akumulasi_maret
  macam        hitung
  nama         Akumulasi penyusutan per 31 Maret
  penjelasan   12.000.000 ÷ 36 = 333.333,33…, dibulatkan ke bawah menjadi
               333.333 sebulan. Tiga bulan sudah dimulai: 999.999.
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    a1   jenis        Aset             berlaku 1 Jan 2026
    a1   harga        12.000.000 IDR   berlaku 1 Jan 2026
    a1   nilai_sisa   0 IDR            berlaku 1 Jan 2026
    a1   umur         36 bulan         berlaku 1 Jan 2026
    a1   mulai_pakai  1 Jan 2026       berlaku 1 Jan 2026
  tanya        a1.akumulasi_penyusutan   T: 31 Mar 2026   D: 31 Mar 2026
  hasil        999.999 IDR

contoh nilai_buku_juni
  macam        hitung
  nama         Nilai buku per 30 Juni
  penjelasan   Enam bulan sudah dimulai: 12.000.000 − 6 × 333.333 =
               10.000.002.
  zona         WIB
  fakta        sama dengan akumulasi_maret
  tanya        a1.nilai_buku   T: 30 Jun 2026   D: 30 Jun 2026
  hasil        10.000.002 IDR

contoh penyusutan_bulan_pertama
  macam        hitung
  nama         Penyusutan bulan pertama
  penjelasan   Bulan 1 sampai 35 masing-masing 333.333.
  zona         WIB
  fakta        sama dengan akumulasi_maret
  tanya        a1.penyusutan_bulan_ini   T: 15 Jan 2026   D: 15 Jan 2026
  hasil        333.333 IDR

contoh penyusutan_bulan_terakhir
  macam        hitung
  nama         Penyusutan bulan terakhir menerima sisa
  penjelasan   Bulan 36, Desember 2028: 12.000.000 − 35 × 333.333 = 333.345,
               sehingga jumlah 36 bulan tepat 12.000.000.
  zona         WIB
  fakta        sama dengan akumulasi_maret
  tanya        a1.penyusutan_bulan_ini   T: 15 Des 2028   D: 15 Des 2028
  hasil        333.345 IDR
```

## K5. Alokasi biaya menurut luas

Departemen diurutkan dengan `menurut_anggota` sebelum dibagi, karena
`bagi_habis` memerlukan daftar yang berurutan.

```uniti
modul kertas/k5@v1
  pakai uniti/hitung@v1

konsep Biaya
konsep Departemen

sifat jumlah : angka (uang, bertambah)
sifat luas : angka (panjang², posisi)

berlaku untuk Biaya:
  jumlah       wajib

berlaku untuk Departemen:
  luas         wajib

bantu Biaya.alokasi : kumpulan:
  bagi_habis(ini.jumlah,
             menurut_anggota(tiap(semua(Departemen), d: {anggota: d, bobot: d.luas})),
             1 IDR, pecahan_terbesar)

hitungan Biaya.bagian(departemen) : angka (uang, bertambah), tertutup:
  jumlah(ini.alokasi, b: jika b.anggota = departemen maka b.bagian selain itu 0 IDR)

hitungan Biaya.teralokasi : angka (uang, bertambah), tertutup:
  jumlah(ini.alokasi, b: b.bagian)

contoh bagian_departemen_a
  macam        hitung
  nama         Bagian departemen A
  penjelasan   Sewa 10.000.000 dibagi menurut luas 120, 80, dan 100 m².
               A: 10.000.000 × 120 ÷ 300 = 4.000.000 tepat.
  zona         WIB
  fakta        dicatat 31 Okt 2026 09.00
    sewa_okt  jenis   Biaya            berlaku 1 Okt 2026
    sewa_okt  jumlah  10.000.000 IDR   berlaku 1 Okt 2026
    a         jenis   Departemen       berlaku 1 Jan 2026
    a         luas    120 m²           berlaku 1 Jan 2026
    b         jenis   Departemen       berlaku 1 Jan 2026
    b         luas    80 m²            berlaku 1 Jan 2026
    c         jenis   Departemen       berlaku 1 Jan 2026
    c         luas    100 m²           berlaku 1 Jan 2026
  tanya        sewa_okt.bagian(a)   T: 31 Okt 2026   D: 31 Okt 2026 12.00
  hasil        4.000.000 IDR

contoh bagian_departemen_b
  macam        hitung
  nama         Departemen B menerima sisa
  penjelasan   B: 2.666.666,67, dibulatkan ke bawah 2.666.666. Sisa 1 rupiah
               diberikan ke B, karena pecahannya (0,67) paling besar.
  zona         WIB
  fakta        sama dengan bagian_departemen_a
  tanya        sewa_okt.bagian(b)   T: 31 Okt 2026   D: 31 Okt 2026 12.00
  hasil        2.666.667 IDR

contoh bagian_departemen_c
  macam        hitung
  nama         Bagian departemen C
  penjelasan   C: 3.333.333,33, dibulatkan ke bawah 3.333.333.
  zona         WIB
  fakta        sama dengan bagian_departemen_a
  tanya        sewa_okt.bagian(c)   T: 31 Okt 2026   D: 31 Okt 2026 12.00
  hasil        3.333.333 IDR

contoh tidak_ada_sisa_hilang
  macam        hitung
  nama         Jumlah bagian tepat sama dengan biaya
  penjelasan   4.000.000 + 2.666.667 + 3.333.333 = 10.000.000. Bila setiap
               bagian dibulatkan sendiri-sendiri, jumlahnya 9.999.999 atau
               10.000.001.
  zona         WIB
  fakta        sama dengan bagian_departemen_a
  tanya        sewa_okt.teralokasi   T: 31 Okt 2026   D: 31 Okt 2026 12.00
  hasil        10.000.000 IDR

contoh seri_sisa_ke_yang_lebih_dulu
  macam        hitung
  nama         Titik batas: pecahan sama, sisa ke departemen yang lebih dulu
  penjelasan   Tiga departemen sama luas: masing-masing 3.333.333,33, dan
               pecahannya sama. Sisa 1 rupiah diberikan menurut pemecah seri
               (06 §2.6): C lebih dulu berlaku, jadi C yang menerimanya,
               walaupun namanya di urutan terakhir.
  zona         WIB
  fakta        dicatat 31 Okt 2026 09.00
    sewa_okt  jenis   Biaya            berlaku 1 Okt 2026
    sewa_okt  jumlah  10.000.000 IDR   berlaku 1 Okt 2026
    a         jenis   Departemen       berlaku 1 Jan 2026
    a         luas    100 m²           berlaku 1 Jan 2026
    b         jenis   Departemen       berlaku 1 Jan 2026
    b         luas    100 m²           berlaku 1 Jan 2026
    c         jenis   Departemen       berlaku 1 Jan 2025
    c         luas    100 m²           berlaku 1 Jan 2025
  tanya        sewa_okt.bagian(c)   T: 31 Okt 2026   D: 31 Okt 2026 12.00
  hasil        3.333.334 IDR

contoh seri_yang_lain_tanpa_sisa
  macam        hitung
  nama         Titik batas: departemen lain dengan pecahan sama
  penjelasan   A tidak menerima sisa: 3.333.333.
  zona         WIB
  fakta        sama dengan seri_sisa_ke_yang_lebih_dulu
  tanya        sewa_okt.bagian(a)   T: 31 Okt 2026   D: 31 Okt 2026 12.00
  hasil        3.333.333 IDR
```

## K6. Pengakuan pendapatan bertahap

Sama seperti K4: `deret` bulanan, `bagi_habis` dengan sisa ke bulan terakhir,
lalu dijumlahkan untuk bulan yang sudah dimulai pada *T*.

```uniti
modul kertas/k6@v1
  pakai uniti/hitung@v1

konsep Kontrak

sifat nilai : angka (uang, posisi)
sifat mulai : tanggal
sifat masa : angka (lama_waktu, posisi)

berlaku untuk Kontrak:
  nilai        wajib
  mulai        wajib
  masa         wajib

bantu Kontrak.jadwal : kumpulan:
  bagi_habis(ini.nilai,
             tiap(deret(rentang(ini.mulai, ini.mulai + ini.masa), langkah: 1 bulan),
                  b: {anggota: b, bobot: 1}),
             1 IDR, ke_akhir)

hitungan Kontrak.pendapatan_bulan_ini : angka (uang, bertambah), tertutup:
  jumlah(ini.jadwal, p: jika T dalam p.anggota maka p.bagian selain itu 0 IDR)

hitungan Kontrak.diakui : angka (uang, posisi), tertutup:
  jumlah(ini.jadwal, p: jika p.anggota.mulai ≤ T maka p.bagian selain itu 0 IDR)

hitungan Kontrak.belum_diakui : angka (uang, posisi), tertutup:
  ini.nilai − ini.diakui

contoh diakui_juni
  macam        hitung
  nama         Pendapatan diakui per 30 Juni
  penjelasan   10.000.000 ÷ 12 = 833.333,33…, dibulatkan ke bawah 833.333.
               Februari sampai Juni sudah dimulai: 5 × 833.333 = 4.166.665.
  zona         WIB
  fakta        dicatat 1 Feb 2026 09.00
    l1   jenis   Kontrak          berlaku 1 Feb 2026
    l1   nilai   10.000.000 IDR   berlaku 1 Feb 2026
    l1   mulai   1 Feb 2026       berlaku 1 Feb 2026
    l1   masa    12 bulan         berlaku 1 Feb 2026
  tanya        l1.diakui   T: 30 Jun 2026   D: 30 Jun 2026
  hasil        4.166.665 IDR

contoh belum_diakui_juni
  macam        hitung
  nama         Pendapatan belum diakui per 30 Juni
  penjelasan   10.000.000 − 4.166.665 = 5.833.335. Ini pendapatan diterima di
               muka bila seluruh kontrak sudah dibayar di depan.
  zona         WIB
  fakta        sama dengan diakui_juni
  tanya        l1.belum_diakui   T: 30 Jun 2026   D: 30 Jun 2026
  hasil        5.833.335 IDR

contoh pendapatan_bulan_biasa
  macam        hitung
  nama         Pendapatan satu bulan
  penjelasan   Bulan pertama sampai kesebelas masing-masing 833.333.
  zona         WIB
  fakta        sama dengan diakui_juni
  tanya        l1.pendapatan_bulan_ini   T: 15 Feb 2026   D: 15 Feb 2026
  hasil        833.333 IDR

contoh pendapatan_bulan_terakhir
  macam        hitung
  nama         Bulan terakhir menerima sisa
  penjelasan   Januari 2027: 10.000.000 − 11 × 833.333 = 833.337.
  zona         WIB
  fakta        sama dengan diakui_juni
  tanya        l1.pendapatan_bulan_ini   T: 15 Jan 2027   D: 15 Jan 2027
  hasil        833.337 IDR
```
