# Di luar aturan hitung

Kasus B1 sampai B4 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.M). Kasus ini sengaja tidak dihitung: hasilnya penetapan atau perkiraan,
dan dicatat sebagai fakta lewat aksi
([`keputusan/0025`](../../../keputusan/0025-tiga-golongan-angka.md)). Yang
diuji adalah bahwa fakta itu bisa dicatat, dengan pelaku dan penyetujunya, lalu
dibaca kembali seperti sifat lain.

Tingkat keyakinan dan sumber aksi tidak bisa ditulis di baris `aksi`
(lampiran A §2.9). Keduanya tidak dibaca aturan mana pun, jadi tidak
memengaruhi hasil contoh.

```uniti
modul kertas/b@v1

konsep Produk
konsep Ramalan
konsep Faktur
konsep Pembayaran
konsep Perawat
konsep Jaga

sifat produk : rujukan Produk
sifat bulan : tanggal
sifat jumlah : angka (posisi)
sifat nomor : teks
sifat faktur : rujukan Faktur
sifat perawat : rujukan Perawat
sifat mulai : saat

berlaku untuk Ramalan:
  produk       wajib
  bulan        wajib
  jumlah       wajib

berlaku untuk Faktur:
  nomor        wajib

berlaku untuk Pembayaran:
  faktur       wajib

berlaku untuk Jaga:
  perawat      wajib
  mulai        wajib

contoh b1_ramalan_penjualan
  macam        terima
  nama         B1. Ramalan penjualan bulan depan
  penjelasan   Perkiraan. Dicatat dengan pelaku model ramalan, bukan
               dihitung.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    tenda  jenis   Produk   berlaku 1 Jan 2026
  aksi         dicatat 25 Okt 2026 02.00, pelaku model_ramalan_v2
    r1     jenis   Ramalan      berlaku 25 Okt 2026
    r1     produk  tenda        berlaku 25 Okt 2026
    r1     bulan   1 Nov 2026   berlaku 25 Okt 2026
    r1     jumlah  120          berlaku 25 Okt 2026
  hasil        diterima
  tanya        r1.jumlah   T: 25 Okt 2026   D: 25 Okt 2026 03.00
  hasil        120

contoh b2_nomor_faktur
  macam        terima
  nama         B2. Nomor faktur berurutan
  penjelasan   Penetapan. Nomor ditetapkan saat faktur dicatat, bukan
               dihitung dari faktur sebelumnya.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    tenda  jenis   Produk   berlaku 1 Jan 2026
  aksi         dicatat 12 Okt 2026 10.00, pelaku kasir
    f12    jenis   Faktur   berlaku 12 Okt 2026
    f12    nomor   "F-12"   berlaku 12 Okt 2026
  hasil        diterima
  tanya        f12.nomor   T: 12 Okt 2026   D: 12 Okt 2026 11.00
  hasil        "F-12"

contoh b3_pelanggan_memilih_faktur
  macam        terima
  nama         B3. Pelanggan memilih membayar faktur F-12
  penjelasan   Penetapan. Pilihan pelanggan dicatat sebagai fakta.
  zona         WIB
  fakta        dicatat 12 Okt 2026 10.00
    f11    jenis   Faktur   berlaku 10 Okt 2026
    f11    nomor   "F-11"   berlaku 10 Okt 2026
    f12    jenis   Faktur   berlaku 12 Okt 2026
    f12    nomor   "F-12"   berlaku 12 Okt 2026
  aksi         dicatat 20 Okt 2026 14.00, pelaku kasir
    pb1    jenis   Pembayaran   berlaku 20 Okt 2026
    pb1    faktur  f12          berlaku 20 Okt 2026
  hasil        diterima
  tanya        pb1.faktur   T: 20 Okt 2026   D: 20 Okt 2026 15.00
  hasil        f12

contoh b4_jadwal_jaga
  macam        terima
  nama         B4. Jadwal jaga perawat terbaik
  penjelasan   Perkiraan. Dibuat penjadwal otomatis, disetujui kepala
               perawat, lalu dicatat sebagai fakta jadwal.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    sari   jenis   Perawat   berlaku 1 Jan 2026
  aksi         dicatat 25 Okt 2026 16.00, pelaku penjadwal_otomatis, penyetuju kepala_perawat
    j1     jenis    Jaga                   berlaku 25 Okt 2026
    j1     perawat  sari                   berlaku 25 Okt 2026
    j1     mulai    1 Nov 2026 07.00       berlaku 25 Okt 2026
  hasil        diterima
  tanya        j1.perawat   T: 25 Okt 2026   D: 25 Okt 2026 17.00
  hasil        sari
```
