# Persediaan

Kasus P1 sampai P4 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.B), ditulis dalam notasi acuan dengan inti dan pustaka hitung.

## P1. Stok tersedia dari tiga modul

Kamus persediaan memiliki `Barang.tersedia`, terbuka, beserta sifat `barang`
dan `jumlah` yang dipakai ketiga modul penyumbang. Modul penyewaan milik Rudi.
Organisasi pertama memasang ketiganya; organisasi kedua tidak memasang modul
Rudi.

```uniti
modul kertas/p1-persediaan@v1

konsep Barang

sifat barang : rujukan Barang
sifat jumlah : angka (posisi)

hitungan Barang.tersedia : angka (posisi), terbuka:
  jumlah(sumbangan)

modul kertas/p1-pembelian@v1
  pakai kertas/p1-persediaan@v1

konsep Penerimaan

berlaku untuk Penerimaan:
  barang       wajib
  jumlah       wajib

sumbangan diterima ke Barang.tersedia:
  jumlah(semua(Penerimaan, p: p.barang = ini), p: p.jumlah)

modul kertas/p1-penjualan@v1
  pakai kertas/p1-persediaan@v1

konsep Penjualan

berlaku untuk Penjualan:
  barang       wajib
  jumlah       wajib

sumbangan terjual ke Barang.tersedia:
  − jumlah(semua(Penjualan, j: j.barang = ini), j: j.jumlah)

modul rudi/p1-penyewaan@v1
  pakai kertas/p1-persediaan@v1

konsep Sewa

sifat mulai : tanggal
sifat selesai : tanggal

berlaku untuk Sewa:
  barang       wajib
  jumlah       wajib
  mulai        wajib
  selesai      wajib

bantu Sewa.masa : rentang:
  rentang(ini.mulai, ini.selesai)

sumbangan sedang_disewa ke Barang.tersedia:
  − jumlah(semua(Sewa, s: s.barang = ini dan T dalam s.masa), s: s.jumlah)

modul kertas/p1-toko@v1
  pakai kertas/p1-persediaan@v1
  pakai kertas/p1-pembelian@v1
  pakai kertas/p1-penjualan@v1
  pakai rudi/p1-penyewaan@v1

contoh tersedia_saat_disewa
  macam        hitung
  nama         Stok tersedia saat dua unit disewa
  penjelasan   Diterima 10, dijual 3, dan 2 sedang disewa untuk 5 sampai
               8 Oktober: 10 − 3 − 2 = 5.
  zona         WIB
  fakta        dicatat 5 Okt 2026 09.00
    t4   jenis    Barang       berlaku 1 Okt 2026
    e1   jenis    Penerimaan   berlaku 1 Okt 2026
    e1   barang   t4           berlaku 1 Okt 2026
    e1   jumlah   10           berlaku 1 Okt 2026
    j1   jenis    Penjualan    berlaku 4 Okt 2026
    j1   barang   t4           berlaku 4 Okt 2026
    j1   jumlah   3            berlaku 4 Okt 2026
    s1   jenis    Sewa         berlaku 2 Okt 2026
    s1   barang   t4           berlaku 2 Okt 2026
    s1   jumlah   2            berlaku 2 Okt 2026
    s1   mulai    5 Okt 2026   berlaku 2 Okt 2026
    s1   selesai  8 Okt 2026   berlaku 2 Okt 2026
  tanya        t4.tersedia   T: 6 Okt 2026   D: 6 Okt 2026
  hasil        5

contoh tersedia_sesudah_kembali
  macam        hitung
  nama         Stok tersedia sesudah sewa selesai
  penjelasan   Tenda kembali 8 Oktober: 10 − 3 = 7.
  zona         WIB
  fakta        sama dengan tersedia_saat_disewa
  tanya        t4.tersedia   T: 9 Okt 2026   D: 9 Okt 2026
  hasil        7

contoh tersedia_hari_mulai_sewa
  macam        hitung
  nama         Titik batas: hari pertama sewa
  penjelasan   Rentang menyertakan tanggal awalnya, jadi pada 5 Oktober
               tenda sudah disewa: 10 − 3 − 2 = 5.
  zona         WIB
  fakta        sama dengan tersedia_saat_disewa
  tanya        t4.tersedia   T: 5 Okt 2026   D: 5 Okt 2026 12.00
  hasil        5

contoh tersedia_hari_selesai_sewa
  macam        hitung
  nama         Titik batas: hari selesai sewa
  penjelasan   Rentang tidak menyertakan tanggal akhirnya, jadi pada
               8 Oktober tenda sudah kembali: 10 − 3 = 7.
  zona         WIB
  fakta        sama dengan tersedia_saat_disewa
  tanya        t4.tersedia   T: 8 Okt 2026   D: 8 Okt 2026
  hasil        7

modul kertas/p1-toko-tanpa-sewa@v1
  pakai kertas/p1-persediaan@v1
  pakai kertas/p1-pembelian@v1
  pakai kertas/p1-penjualan@v1

contoh tanpa_modul_sewa
  macam        hitung
  nama         Organisasi tanpa modul sewa
  penjelasan   Tanpa modul Rudi tidak ada sumbangan sewa: 10 − 3 = 7, juga
               pada 6 Oktober.
  zona         WIB
  fakta        dicatat 5 Okt 2026 09.00
    t4   jenis    Barang       berlaku 1 Okt 2026
    e1   jenis    Penerimaan   berlaku 1 Okt 2026
    e1   barang   t4           berlaku 1 Okt 2026
    e1   jumlah   10           berlaku 1 Okt 2026
    j1   jenis    Penjualan    berlaku 4 Okt 2026
    j1   barang   t4           berlaku 4 Okt 2026
    j1   jumlah   3            berlaku 4 Okt 2026
  tanya        t4.tersedia   T: 6 Okt 2026   D: 6 Okt 2026
  hasil        7
```

Modul yang tidak dipasang juga tidak bisa disebut di contoh, sehingga contoh
terakhir tidak memuat sewa sama sekali. Uji kertas menyebut sewa yang dicatat
tetapi modulnya tidak dipasang; keadaan itu tidak bisa ditulis sebagai contoh.

## P2. Harga pokok dengan FIFO

Di uji kertas mutasi masuk dan keluar dibedakan dengan `m.jenis`, padahal
`jenis` adalah sifat dasar untuk konsep sebuah hal. Di sini sifatnya `macam`.
Keadaan awal memakai `0 IDR`, supaya harga pokok tetap bersatuan walaupun
belum ada barang keluar (HITUNG-55).

```uniti
modul kertas/p2@v1

konsep Barang
konsep Mutasi

daftar MacamMutasi, tertutup
  pilihan:
    masuk
    keluar

sifat barang : rujukan Barang
sifat tanggal : tanggal
sifat macam : pilihan MacamMutasi
sifat jumlah : angka (posisi)
sifat harga : angka (uang, posisi)

berlaku untuk Mutasi:
  barang       wajib
  tanggal      wajib
  macam        wajib
  jumlah       wajib
  harga

bantu Barang.fifo : rekaman:
  lipat(semua(Mutasi, m: m.barang = ini),
        urut: m: m.tanggal,
        awal: {lapisan: [], hpp: 0 IDR},
        langkah: (k, m):
          jika m.macam = masuk
          maka k dengan lapisan = tambah_akhir(k.lapisan, {jumlah: m.jumlah, harga: m.harga})
          selain itu keluarkan(k, m.jumlah))

bantu keluarkan(k, n) : rekaman:
  misalkan h = lipat(k.lapisan,
                     awal: {perlu: n, lapisan: [], hpp: k.hpp},
                     langkah: (a, l):
                       misalkan ambil = terkecil(l.jumlah, a.perlu)
                       {perlu: a.perlu − ambil,
                        hpp: a.hpp + ambil × l.harga,
                        lapisan: jika l.jumlah > ambil
                                 maka tambah_akhir(a.lapisan, l dengan jumlah = l.jumlah − ambil)
                                 selain itu a.lapisan})
  jika h.perlu > 0 maka tidak_dapat_dihitung("stok tidak cukup")
  selain itu {lapisan: h.lapisan, hpp: h.hpp}

hitungan Barang.hpp : angka (uang, bertambah), tertutup:
  ini.fifo.hpp

hitungan Barang.nilai_persediaan : angka (uang, posisi), tertutup:
  jumlah(ini.fifo.lapisan, l: l.jumlah × l.harga)

contoh hpp_keluar_pertama
  macam        hitung
  nama         Harga pokok keluar pertama
  penjelasan   Keluar 15 pada 7 Oktober: 10 × 100.000 dari lapisan pertama
               dan 5 × 120.000 dari lapisan kedua = 1.600.000.
  zona         WIB
  fakta        dicatat 10 Okt 2026 09.00
    b1   jenis     Barang        berlaku 1 Okt 2026
    m1   jenis     Mutasi        berlaku 1 Okt 2026
    m1   barang    b1            berlaku 1 Okt 2026
    m1   tanggal   1 Okt 2026    berlaku 1 Okt 2026
    m1   macam     masuk         berlaku 1 Okt 2026
    m1   jumlah    10            berlaku 1 Okt 2026
    m1   harga     100.000 IDR   berlaku 1 Okt 2026
    m2   jenis     Mutasi        berlaku 5 Okt 2026
    m2   barang    b1            berlaku 5 Okt 2026
    m2   tanggal   5 Okt 2026    berlaku 5 Okt 2026
    m2   macam     masuk         berlaku 5 Okt 2026
    m2   jumlah    10            berlaku 5 Okt 2026
    m2   harga     120.000 IDR   berlaku 5 Okt 2026
    m3   jenis     Mutasi        berlaku 7 Okt 2026
    m3   barang    b1            berlaku 7 Okt 2026
    m3   tanggal   7 Okt 2026    berlaku 7 Okt 2026
    m3   macam     keluar        berlaku 7 Okt 2026
    m3   jumlah    15            berlaku 7 Okt 2026
    m4   jenis     Mutasi        berlaku 9 Okt 2026
    m4   barang    b1            berlaku 9 Okt 2026
    m4   tanggal   9 Okt 2026    berlaku 9 Okt 2026
    m4   macam     keluar        berlaku 9 Okt 2026
    m4   jumlah    3             berlaku 9 Okt 2026
  tanya        b1.hpp   T: 8 Okt 2026   D: 10 Okt 2026 12.00
  hasil        1.600.000 IDR

contoh hpp_sesudah_dua_keluar
  macam        hitung
  nama         Harga pokok sesudah dua kali keluar
  penjelasan   Keluar 3 pada 9 Oktober: 3 × 120.000 = 360.000. Jumlahnya
               1.600.000 + 360.000 = 1.960.000.
  zona         WIB
  fakta        sama dengan hpp_keluar_pertama
  tanya        b1.hpp   T: 10 Okt 2026   D: 10 Okt 2026 12.00
  hasil        1.960.000 IDR

contoh nilai_persediaan_tersisa
  macam        hitung
  nama         Nilai persediaan yang tersisa
  penjelasan   Tersisa 2 unit dari lapisan 120.000: 240.000. Pemeriksaan:
               2.200.000 − 1.960.000 = 240.000.
  zona         WIB
  fakta        sama dengan hpp_keluar_pertama
  tanya        b1.nilai_persediaan   T: 10 Okt 2026   D: 10 Okt 2026 12.00
  hasil        240.000 IDR
```

## P3. Harga pokok rata-rata bergerak

Uji kertas hanya menceritakan aturannya. Di sini ditulis utuh. Tanggal mutasi
tidak ada di uji kertas, dan ditambahkan.

```uniti
modul kertas/p3@v1

konsep Barang
konsep Mutasi

daftar MacamMutasi, tertutup
  pilihan:
    masuk
    keluar

sifat barang : rujukan Barang
sifat tanggal : tanggal
sifat macam : pilihan MacamMutasi
sifat jumlah : angka (posisi)
sifat harga : angka (uang, posisi)

berlaku untuk Mutasi:
  barang       wajib
  tanggal      wajib
  macam        wajib
  jumlah       wajib
  harga

bantu Barang.rata_bergerak : rekaman:
  lipat(semua(Mutasi, m: m.barang = ini),
        urut: m: m.tanggal,
        awal: {jumlah: 0, nilai: 0 IDR, hpp: 0 IDR},
        langkah: (k, m):
          jika m.macam = masuk
          maka k dengan jumlah = k.jumlah + m.jumlah dengan nilai = k.nilai + m.jumlah × m.harga
          selain itu {jumlah: k.jumlah − m.jumlah,
                      nilai: k.nilai − k.nilai × m.jumlah ÷ k.jumlah,
                      hpp: k.hpp + k.nilai × m.jumlah ÷ k.jumlah})

hitungan Barang.stok : angka (posisi), tertutup:
  ini.rata_bergerak.jumlah

hitungan Barang.nilai_persediaan : angka (uang, posisi), tertutup:
  ini.rata_bergerak.nilai

hitungan Barang.hpp : angka (uang, bertambah), tertutup:
  ini.rata_bergerak.hpp

contoh hpp_sesudah_keluar_15
  macam        hitung
  nama         Harga pokok sesudah keluar 15
  penjelasan   20 unit senilai 2.200.000, rata-rata 110.000. Keluar 15:
               15 × 110.000 = 1.650.000.
  zona         WIB
  fakta        dicatat 20 Okt 2026 09.00
    b1   jenis     Barang        berlaku 1 Okt 2026
    m1   jenis     Mutasi        berlaku 1 Okt 2026
    m1   barang    b1            berlaku 1 Okt 2026
    m1   tanggal   1 Okt 2026    berlaku 1 Okt 2026
    m1   macam     masuk         berlaku 1 Okt 2026
    m1   jumlah    10            berlaku 1 Okt 2026
    m1   harga     100.000 IDR   berlaku 1 Okt 2026
    m2   jenis     Mutasi        berlaku 5 Okt 2026
    m2   barang    b1            berlaku 5 Okt 2026
    m2   tanggal   5 Okt 2026    berlaku 5 Okt 2026
    m2   macam     masuk         berlaku 5 Okt 2026
    m2   jumlah    10            berlaku 5 Okt 2026
    m2   harga     120.000 IDR   berlaku 5 Okt 2026
    m3   jenis     Mutasi        berlaku 7 Okt 2026
    m3   barang    b1            berlaku 7 Okt 2026
    m3   tanggal   7 Okt 2026    berlaku 7 Okt 2026
    m3   macam     keluar        berlaku 7 Okt 2026
    m3   jumlah    15            berlaku 7 Okt 2026
    m4   jenis     Mutasi        berlaku 12 Okt 2026
    m4   barang    b1            berlaku 12 Okt 2026
    m4   tanggal   12 Okt 2026   berlaku 12 Okt 2026
    m4   macam     masuk         berlaku 12 Okt 2026
    m4   jumlah    5             berlaku 12 Okt 2026
    m4   harga     130.000 IDR   berlaku 12 Okt 2026
    m5   jenis     Mutasi        berlaku 15 Okt 2026
    m5   barang    b1            berlaku 15 Okt 2026
    m5   tanggal   15 Okt 2026   berlaku 15 Okt 2026
    m5   macam     keluar        berlaku 15 Okt 2026
    m5   jumlah    3             berlaku 15 Okt 2026
  tanya        b1.hpp   T: 10 Okt 2026   D: 20 Okt 2026 12.00
  hasil        1.650.000 IDR

contoh hpp_akhir
  macam        hitung
  nama         Harga pokok sesudah semua mutasi
  penjelasan   Masuk 5 @130.000: 10 unit senilai 1.200.000, rata-rata
               120.000. Keluar 3: 360.000. Jumlahnya 1.650.000 + 360.000 =
               2.010.000.
  zona         WIB
  fakta        sama dengan hpp_sesudah_keluar_15
  tanya        b1.hpp   T: 16 Okt 2026   D: 20 Okt 2026 12.00
  hasil        2.010.000 IDR

contoh nilai_akhir
  macam        hitung
  nama         Nilai persediaan sesudah semua mutasi
  penjelasan   1.200.000 − 360.000 = 840.000.
  zona         WIB
  fakta        sama dengan hpp_sesudah_keluar_15
  tanya        b1.nilai_persediaan   T: 16 Okt 2026   D: 20 Okt 2026 12.00
  hasil        840.000 IDR

contoh stok_akhir
  macam        hitung
  nama         Stok sesudah semua mutasi
  penjelasan   10 + 10 − 15 + 5 − 3 = 7.
  zona         WIB
  fakta        sama dengan hpp_sesudah_keluar_15
  tanya        b1.stok   T: 16 Okt 2026   D: 20 Okt 2026 12.00
  hasil        7
```

## P4. Stok tidak boleh negatif, termasuk sewa yang akan datang

Di uji kertas, tersedia datang dari P1. Di sini stok dicatat langsung supaya
kasusnya berdiri sendiri, dikurangi sewa yang sedang berjalan.

Uji kertas mengharapkan penolakan menyebut 21 Oktober. Penolakan menyebut waktu
berlaku tempat syarat dibaca, yaitu waktu berlaku aksi; 21 Oktober adalah
hari di dalam ungkapan syarat itu, dan tidak sampai ke penolakan (temuan A30,
keputusan 0047).

```uniti
modul kertas/p4@v1

konsep Barang
konsep Sewa

sifat stok : angka (posisi)
sifat barang : rujukan Barang
sifat jumlah : angka (posisi)
sifat mulai : tanggal
sifat selesai : tanggal

berlaku untuk Barang:
  stok

berlaku untuk Sewa:
  barang       wajib
  jumlah       wajib
  mulai        wajib
  selesai      wajib

bantu Sewa.masa : rentang:
  rentang(ini.mulai, ini.selesai)

hitungan Barang.tersedia : angka (posisi), tertutup:
  ini.stok − jumlah(semua(Sewa, s: s.barang = ini dan T dalam s.masa), s: s.jumlah)

syarat Sewa.barang_cukup
  label.id     Barang cukup
  arti.id      Barang yang disewa tersedia setiap hari selama masa sewa.
  pesan.id     Stok barang ini tidak cukup pada sebagian masa sewa.
  aturan:
    semua_benar(deret(ini.masa, langkah: 1 hari),
                h: pada(h, ini.barang.tersedia) ≥ 0)

contoh stok_cukup
  macam        terima
  nama         Stok cukup setiap hari
  penjelasan   Stok 5, belum ada sewa lain. Sewa baru 2 unit untuk 20 sampai
               22 Oktober. Sesudahnya tersedia 3 pada 20 Oktober.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    t4   jenis   Barang   berlaku 1 Okt 2026
    t4   stok    5        berlaku 1 Okt 2026
  aksi         dicatat 15 Okt 2026 10.00
    r2   jenis    Sewa          berlaku 15 Okt 2026
    r2   barang   t4            berlaku 15 Okt 2026
    r2   jumlah   2             berlaku 15 Okt 2026
    r2   mulai    20 Okt 2026   berlaku 15 Okt 2026
    r2   selesai  22 Okt 2026   berlaku 15 Okt 2026
  hasil        diterima
  tanya        t4.tersedia   T: 20 Okt 2026   D: 15 Okt 2026 12.00
  hasil        3

contoh stok_kurang_satu_hari
  macam        tolak
  nama         Stok kurang pada satu hari
  penjelasan   Sewa lain memakai 4 unit pada 21 Oktober, sehingga tersedia
               tinggal 1. Sewa baru 2 unit untuk 20 sampai 22 Oktober ditolak,
               walaupun pada 20 Oktober stoknya cukup.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    t4   jenis    Barang        berlaku 1 Okt 2026
    t4   stok     5             berlaku 1 Okt 2026
    s0   jenis    Sewa          berlaku 1 Okt 2026
    s0   barang   t4            berlaku 1 Okt 2026
    s0   jumlah   4             berlaku 1 Okt 2026
    s0   mulai    21 Okt 2026   berlaku 1 Okt 2026
    s0   selesai  22 Okt 2026   berlaku 1 Okt 2026
  aksi         dicatat 15 Okt 2026 10.00
    r2   jenis    Sewa          berlaku 15 Okt 2026
    r2   barang   t4            berlaku 15 Okt 2026
    r2   jumlah   2             berlaku 15 Okt 2026
    r2   mulai    20 Okt 2026   berlaku 15 Okt 2026
    r2   selesai  22 Okt 2026   berlaku 15 Okt 2026
  hasil        ditolak oleh barang_cukup, hal r2, pada 15 Okt 2026
```
