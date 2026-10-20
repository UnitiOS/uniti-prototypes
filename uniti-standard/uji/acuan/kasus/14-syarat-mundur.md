# Syarat dan perubahan mundur

Langkah 6 penghitung acuan: 06 §2.12 langkah 2 dan 3, terutama untuk koreksi
yang waktu berlakunya jauh di masa lalu (06 §8 pertanyaan 4). Kasus ini bukan
dari uji kertas.

## Stok yang dikoreksi mundur

Stok dihitung dari penerimaan dan penjualan, dan tidak boleh negatif. Koreksi
mengganti jumlah penerimaan pada waktu berlakunya yang lama. Akibatnya
terlihat pada penjualan sesudahnya, yang tidak disentuh koreksi itu.

```uniti
modul acuan/stok-mundur@v1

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

contoh koreksi_mundur_aman
  macam        terima
  nama         Koreksi mundur yang tidak membuat stok negatif
  penjelasan   Diterima 10 pada 1 Oktober, dijual 8 pada 5 Oktober. Pada
               20 Oktober penerimaan itu dikoreksi menjadi 9. Stok pada
               5 Oktober menjadi 1.
  zona         WIB
  fakta        dicatat 6 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Okt 2026
    e1       jenis    Penerimaan   berlaku 1 Okt 2026
    e1       barang   t4           berlaku 1 Okt 2026
    f1: e1   jumlah   10           berlaku 1 Okt 2026
    j1       jenis    Penjualan    berlaku 5 Okt 2026
    j1       barang   t4           berlaku 5 Okt 2026
    j1       jumlah   8            berlaku 5 Okt 2026
  aksi         dicatat 20 Okt 2026 10.00
    f2: e1   jumlah   9            berlaku 1 Okt 2026   mengoreksi f1
  hasil        diterima
  tanya        t4.stok   T: 5 Okt 2026   D: 20 Okt 2026 12.00
  hasil        1

contoh koreksi_mundur_melanggar
  macam        tolak
  nama         Koreksi mundur yang membuat stok negatif sesudahnya
  penjelasan   Penerimaan dikoreksi menjadi 5. Pada 1 Oktober, waktu
               berlaku koreksi, stoknya 5 dan syarat terpenuhi. Pada
               5 Oktober, saat penjualan berlaku, stoknya 5 − 8 = −3.
               Koreksi ditolak pada 5 Oktober, walaupun penjualan itu
               tidak disentuh koreksi.
  zona         WIB
  fakta        sama dengan koreksi_mundur_aman
  aksi         dicatat 20 Okt 2026 10.00
    f2: e1   jumlah   5            berlaku 1 Okt 2026   mengoreksi f1
  hasil        ditolak oleh stok_tidak_negatif, hal t4, pada 5 Okt 2026

contoh koreksi_jauh_di_masa_lalu
  macam        tolak
  nama         Koreksi sembilan bulan ke belakang
  penjelasan   Diterima 10 pada 15 Januari, lalu dijual 4, 4, dan 2 pada
               Maret, Juni, dan September. Penerimaan Januari dikoreksi
               menjadi 8: stok 8, 4, 0, lalu −2 pada 20 September. Yang
               melanggar adalah penjualan ketiga sesudah koreksi, bukan yang
               pertama.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Jan 2026
    e1       jenis    Penerimaan   berlaku 15 Jan 2026
    e1       barang   t4           berlaku 15 Jan 2026
    f1: e1   jumlah   10           berlaku 15 Jan 2026
    j1       jenis    Penjualan    berlaku 3 Mar 2026
    j1       barang   t4           berlaku 3 Mar 2026
    j1       jumlah   4            berlaku 3 Mar 2026
    j2       jenis    Penjualan    berlaku 10 Jun 2026
    j2       barang   t4           berlaku 10 Jun 2026
    j2       jumlah   4            berlaku 10 Jun 2026
    j3       jenis    Penjualan    berlaku 20 Sep 2026
    j3       barang   t4           berlaku 20 Sep 2026
    j3       jumlah   2            berlaku 20 Sep 2026
  aksi         dicatat 20 Okt 2026 10.00
    f2: e1   jumlah   8            berlaku 15 Jan 2026   mengoreksi f1
  hasil        ditolak oleh stok_tidak_negatif, hal t4, pada 20 Sep 2026

contoh pelanggaran_lama_tidak_menghalangi
  macam        terima
  nama         Stok yang sudah negatif tidak menghalangi aksi lain
  penjelasan   Stok sudah −2 sejak 20 September, sebelum aksi ini (langkah
               4). Penerimaan baru 1 unit pada 25 September membuatnya −1:
               syarat tetap tidak terpenuhi, tetapi bukan karena aksi ini.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    t4       jenis    Barang       berlaku 1 Jan 2026
    e1       jenis    Penerimaan   berlaku 15 Jan 2026
    e1       barang   t4           berlaku 15 Jan 2026
    e1       jumlah   8            berlaku 15 Jan 2026
    j1       jenis    Penjualan    berlaku 20 Sep 2026
    j1       barang   t4           berlaku 20 Sep 2026
    j1       jumlah   10           berlaku 20 Sep 2026
  aksi         dicatat 20 Okt 2026 10.00
    e2       jenis    Penerimaan   berlaku 25 Sep 2026
    e2       barang   t4           berlaku 25 Sep 2026
    e2       jumlah   1            berlaku 25 Sep 2026
  hasil        diterima
```

## Syarat yang membaca aksi

Syaratnya diringkas dari O2. `aksi_ini` hanya punya arti untuk hal yang
disentuh aksi; pembelian lain yang tidak disentuh tidak boleh ikut menolak.

```uniti
modul acuan/izin-mundur@v1

konsep Orang
konsep Pembelian

sifat total : angka (uang, bertambah)

berlaku untuk Pembelian:
  total        wajib

syarat Pembelian.disetujui_bila_besar
  label.id     Disetujui bila besar
  arti.id      Pembelian di atas 10.000.000 punya penyetuju.
  pesan.id     Pembelian di atas 10.000.000 perlu disetujui.
  aturan:
    ini.total ≤ 10.000.000 IDR atau ada(aksi_ini.penyetuju)

contoh kecil_sesudah_besar_yang_lama
  macam        terima
  nama         Pembelian kecil, sementara ada pembelian besar yang lama
  penjelasan   p0 sebesar 12.000.000 sudah tercatat. Andi mencatat p2
               sebesar 8.000.000 tanpa penyetuju. Yang disentuh hanya p2,
               jadi p0 tidak diperiksa ulang dengan penyetuju aksi ini.
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    andi   jenis     Orang            berlaku 2 Jan 2026
    p0     jenis     Pembelian        berlaku 2 Jan 2026
    f0: p0 total     12.000.000 IDR   berlaku 2 Jan 2026
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi
    p2     jenis     Pembelian        berlaku 12 Okt 2026
    p2     total     8.000.000 IDR    berlaku 12 Okt 2026
  hasil        diterima

contoh besar_yang_lama_diubah
  macam        tolak
  nama         Pembelian besar yang lama diubah tanpa penyetuju
  penjelasan   p0 diubah menjadi 13.000.000 tanpa penyetuju. p0 disentuh
               aksi, jadi syaratnya dibaca dengan aksi ini, dan ditolak.
  zona         WIB
  fakta        sama dengan kecil_sesudah_besar_yang_lama
  aksi         dicatat 12 Okt 2026 09.00, pelaku andi
    f1: p0 total     13.000.000 IDR   berlaku 12 Okt 2026   mengganti f0
  hasil        ditolak oleh disetujui_bila_besar, hal p0, pada 12 Okt 2026
```
