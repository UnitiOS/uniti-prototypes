# Organisasi dan tata kelola

Kasus O1 sampai O3 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.J), ditulis dalam notasi acuan. O2 juga ada di
[`00-contoh-bentuk.md`](00-contoh-bentuk.md); di sini kelima barisnya ditulis
persis menurut uji kertas, dengan Budi sebagai staf.

## O1. Biaya menurut bagan organisasi

Biaya langsung dibaca dari fakta biaya dalam periode itu. Uji kertas tidak
menyebutnya; di sini ditulis sebagai sifat hitungan dengan `0 IDR`, karena
unit yang tidak punya biaya menghasilkan jumlah atas kumpulan kosong
(HITUNG-55).

Perusahaan tidak punya induk. Di uji kertas, `u.induk_unit = ini` membandingkan
induk perusahaan, yang kosong, sehingga seluruh biaya tidak dapat dihitung
(06 §2.9). Di sini rujukan yang boleh kosong diperiksa dulu dengan `ada`
(temuan A32).

```uniti
modul kertas/o1@v1

konsep Unit
konsep Biaya

sifat induk_unit : rujukan Unit
sifat unit : rujukan Unit
sifat tanggal : tanggal
sifat jumlah : angka (uang, bertambah)

berlaku untuk Unit:
  induk_unit

berlaku untuk Biaya:
  unit         wajib
  tanggal      wajib
  jumlah       wajib

hitungan Unit.biaya_langsung(periode) : angka (uang, bertambah), tertutup:
  0 IDR + jumlah(semua(Biaya, b: b.unit = ini dan b.tanggal dalam periode), b: b.jumlah)

hitungan Unit.biaya_total(periode) : angka (uang, bertambah), tertutup:
  ini.biaya_langsung(periode)
  + jumlah(semua(Unit, u: ada(u.induk_unit) dan u.induk_unit = ini),
           u: u.biaya_total(periode))

contoh biaya_penjualan
  macam        hitung
  nama         Biaya total bagian penjualan
  penjelasan   Penjualan 10 juta, membawahi Toko A 25 juta dan Toko B 30 juta:
               65 juta.
  zona         WIB
  fakta        dicatat 31 Okt 2026 18.00
    perusahaan  jenis       Unit             berlaku 1 Jan 2026
    penjualan   jenis       Unit             berlaku 1 Jan 2026
    penjualan   induk_unit  perusahaan       berlaku 1 Jan 2026
    gudang      jenis       Unit             berlaku 1 Jan 2026
    gudang      induk_unit  perusahaan       berlaku 1 Jan 2026
    toko_a      jenis       Unit             berlaku 1 Jan 2026
    toko_a      induk_unit  penjualan        berlaku 1 Jan 2026
    toko_b      jenis       Unit             berlaku 1 Jan 2026
    toko_b      induk_unit  penjualan        berlaku 1 Jan 2026
    x1          jenis       Biaya            berlaku 31 Okt 2026
    x1          unit        perusahaan       berlaku 31 Okt 2026
    x1          tanggal     31 Okt 2026      berlaku 31 Okt 2026
    x1          jumlah      5.000.000 IDR    berlaku 31 Okt 2026
    x2          jenis       Biaya            berlaku 31 Okt 2026
    x2          unit        penjualan        berlaku 31 Okt 2026
    x2          tanggal     31 Okt 2026      berlaku 31 Okt 2026
    x2          jumlah      10.000.000 IDR   berlaku 31 Okt 2026
    x3          jenis       Biaya            berlaku 31 Okt 2026
    x3          unit        gudang           berlaku 31 Okt 2026
    x3          tanggal     31 Okt 2026      berlaku 31 Okt 2026
    x3          jumlah      15.000.000 IDR   berlaku 31 Okt 2026
    x4          jenis       Biaya            berlaku 31 Okt 2026
    x4          unit        toko_a           berlaku 31 Okt 2026
    x4          tanggal     31 Okt 2026      berlaku 31 Okt 2026
    x4          jumlah      25.000.000 IDR   berlaku 31 Okt 2026
    x5          jenis       Biaya            berlaku 31 Okt 2026
    x5          unit        toko_b           berlaku 31 Okt 2026
    x5          tanggal     31 Okt 2026      berlaku 31 Okt 2026
    x5          jumlah      30.000.000 IDR   berlaku 31 Okt 2026
  tanya        penjualan.biaya_total(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 1 Nov 2026
  hasil        65.000.000 IDR

contoh biaya_perusahaan
  macam        hitung
  nama         Biaya total perusahaan
  penjelasan   5 + 65 + 15 = 85 juta.
  zona         WIB
  fakta        sama dengan biaya_penjualan
  tanya        perusahaan.biaya_total(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 1 Nov 2026
  hasil        85.000.000 IDR
```

## O2. Pembelian besar perlu persetujuan manajer

```uniti
modul kertas/o2@v1

konsep Orang
konsep Kontrak
konsep Pembelian

daftar Jabatan, tertutup
  pilihan:
    manajer
    staf

sifat karyawan : rujukan Orang
sifat jabatan : pilihan Jabatan
sifat total : angka (uang, bertambah)

berlaku untuk Kontrak:
  karyawan     wajib
  jabatan      wajib

berlaku untuk Pembelian:
  total        wajib

syarat Pembelian.disetujui_bila_besar
  label.id     Disetujui bila besar
  arti.id      Pembelian di atas 10.000.000 disetujui manajer yang bukan
               pelakunya.
  pesan.id     Pembelian di atas 10.000.000 perlu disetujui manajer lain.
  aturan:
    ini.total ≤ 10.000.000 IDR
    atau (ada(aksi_ini.penyetuju)
          dan aksi_ini.penyetuju ≠ aksi_ini.pelaku
          dan ada_yang(semua(Kontrak, k: k.karyawan = aksi_ini.penyetuju),
                       k: k.jabatan = manajer))

contoh kecil_tanpa_penyetuju
  macam        terima
  nama         Pembelian 8.000.000 tanpa penyetuju
  penjelasan   Di bawah batas, jadi tidak perlu disetujui.
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    sari   jenis     Orang     berlaku 2 Jan 2026
    budi   jenis     Orang     berlaku 2 Jan 2026
    andi   jenis     Orang     berlaku 2 Jan 2026
    ks     jenis     Kontrak   berlaku 2 Jan 2026
    ks     karyawan  sari      berlaku 2 Jan 2026
    ks     jabatan   manajer   berlaku 2 Jan 2026
    kb     jenis     Kontrak   berlaku 2 Jan 2026
    kb     karyawan  budi      berlaku 2 Jan 2026
    kb     jabatan   staf      berlaku 2 Jan 2026
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     8.000.000 IDR    berlaku 12 Okt 2026
  hasil        diterima

contoh besar_tanpa_penyetuju
  macam        tolak
  nama         Pembelian 12.000.000 tanpa penyetuju
  penjelasan   Di atas batas dan tidak ada penyetuju.
  zona         WIB
  fakta        sama dengan kecil_tanpa_penyetuju
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     12.000.000 IDR   berlaku 12 Okt 2026
  hasil        ditolak oleh disetujui_bila_besar, hal p1, pada 12 Okt 2026

contoh besar_disetujui_staf
  macam        tolak
  nama         Pembelian 12.000.000 disetujui staf
  penjelasan   Budi menyetujui, tetapi Budi staf, bukan manajer.
  zona         WIB
  fakta        sama dengan kecil_tanpa_penyetuju
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi, penyetuju budi
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     12.000.000 IDR   berlaku 12 Okt 2026
  hasil        ditolak oleh disetujui_bila_besar, hal p1

contoh besar_disetujui_manajer
  macam        terima
  nama         Pembelian 12.000.000 disetujui manajer
  penjelasan   Andi mencatat, Sari manajer menyetujui.
  zona         WIB
  fakta        sama dengan kecil_tanpa_penyetuju
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi, penyetuju sari
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     12.000.000 IDR   berlaku 12 Okt 2026
  hasil        diterima

contoh besar_disetujui_sendiri
  macam        tolak
  nama         Pembelian 12.000.000 disetujui pelakunya sendiri
  penjelasan   Sari manajer, tetapi ia juga pelakunya. Penyetujunya wajib
               orang lain.
  zona         WIB
  fakta        sama dengan kecil_tanpa_penyetuju
  aksi         dicatat 12 Okt 2026 09.00, pelaku sari, penyetuju sari
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     12.000.000 IDR   berlaku 12 Okt 2026
  hasil        ditolak oleh disetujui_bila_besar, hal p1

contoh tepat_batas_tanpa_penyetuju
  macam        terima
  nama         Titik batas: pembelian tepat 10.000.000 tanpa penyetuju
  penjelasan   "Di atas 10.000.000" tidak menyertakan 10.000.000, jadi
               pembelian ini tidak perlu disetujui.
  zona         WIB
  fakta        sama dengan kecil_tanpa_penyetuju
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     10.000.000 IDR   berlaku 12 Okt 2026
  hasil        diterima

contoh lewat_batas_tanpa_penyetuju
  macam        tolak
  nama         Titik batas: pembelian 10.000.001 tanpa penyetuju
  penjelasan   Satu rupiah di atas batas sudah perlu disetujui.
  zona         WIB
  fakta        sama dengan kecil_tanpa_penyetuju
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     10.000.001 IDR   berlaku 12 Okt 2026
  hasil        ditolak oleh disetujui_bila_besar, hal p1, pada 12 Okt 2026
```

## O3. Perpindahan status yang diizinkan

Uji kertas menulis perpindahan sebagai pasangan `(draf, diajukan)`. Tidak ada
pasangan di inti; di sini ditulis sebagai rekaman, seperti di lampiran A §5.

Contoh tolak di sini memerlukan nilai syarat sebelum aksi (06 §2.12 langkah
3), padahal `sebelum(…)` hanya punya arti saat ada aksi. Program menjalankan
usulan temuan A31: syarat yang membaca aksi dibaca sebagai belum ada sebelum
aksi.

```uniti
modul kertas/o3@v1

konsep Dokumen

daftar Status, tertutup
  pilihan:
    draf
    diajukan
    disetujui
    ditolak
    diposting

sifat status : pilihan Status

berlaku untuk Dokumen:
  status       wajib

syarat Dokumen.status_berurutan
  label.id     Status berurutan
  arti.id      Status dokumen hanya berpindah menurut urutan yang diizinkan.
  pesan.id     Perpindahan status ini tidak diizinkan.
  aturan:
    bukan ada(sebelum(ini.status))
    atau sebelum(ini.status) = ini.status
    atau {dari: sebelum(ini.status), ke: ini.status}
         dalam [{dari: draf, ke: diajukan}, {dari: diajukan, ke: disetujui},
                {dari: diajukan, ke: ditolak}, {dari: disetujui, ke: diposting}]

contoh draf_diajukan
  macam        terima
  nama         Draf diajukan
  penjelasan   Draf ke diajukan ada di daftar perpindahan.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    d1       jenis    Dokumen   berlaku 1 Okt 2026
    f1: d1   status   draf      berlaku 1 Okt 2026
  aksi         dicatat 5 Okt 2026 10.00
    f2: d1   status   diajukan  berlaku 5 Okt 2026   mengganti f1
  hasil        diterima

contoh draf_langsung_diposting
  macam        tolak
  nama         Draf langsung diposting
  penjelasan   Draf harus diajukan dan disetujui dulu.
  zona         WIB
  fakta        sama dengan draf_diajukan
  aksi         dicatat 5 Okt 2026 10.00
    f2: d1   status   diposting  berlaku 5 Okt 2026   mengganti f1
  hasil        ditolak oleh status_berurutan, hal d1

contoh diposting_kembali_draf
  macam        tolak
  nama         Dokumen yang sudah diposting terkunci
  penjelasan   Diposting ke draf tidak ada di daftar, jadi dokumen yang sudah
               diposting tidak bisa diubah lagi.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    d1       jenis    Dokumen    berlaku 1 Okt 2026
    f1: d1   status   diposting  berlaku 1 Okt 2026
  aksi         dicatat 5 Okt 2026 10.00
    f2: d1   status   draf       berlaku 5 Okt 2026   mengganti f1
  hasil        ditolak oleh status_berurutan, hal d1
```
