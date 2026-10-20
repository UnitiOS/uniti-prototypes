# Contoh dari dokumen bentuk

Contoh di [`08-bukti.md`](../../../bentuk/08-bukti.md) §4,
[`06-aturan-hitung.md`](../../../bentuk/06-aturan-hitung.md) §4, dan
[`lampiran/A-tata-tulis.md`](../../../lampiran/A-tata-tulis.md) §4, ditulis
lengkap dalam notasi acuan supaya bisa dijalankan penghitung acuan.

Sebagian contoh di dokumen bentuk hanya diceritakan, misalnya contoh terima
`bersambung_tanpa_bentrok` dan contoh tolak dengan penyetuju. Di sini
semuanya ditulis sebagai contoh utuh. Hasil yang diharapkan diambil dari
dokumennya, bukan dari keluaran penghitung (BUKTI-12).

Contoh di lampiran A memakai `uniti/barang@v2`, versi kamus yang dibayangkan.
Kamus pertama yang sebenarnya ada di [`isi/kamus/`](../../../isi/kamus/), dengan
versi v0. Jadi modul `uniti/barang@v2` di bawah hanya tumpuan, supaya modul
penyewaan punya konsep `Barang` untuk dipakai.

## Tumpuan

```uniti
modul uniti/barang@v2

konsep Barang
```

## Penyewaan

Modul dan contoh dari lampiran A §4, tanpa perubahan.

```uniti
modul rudi/penyewaan@v3
  pakai uniti/barang@v2

konsep Sewa
  label.id     Sewa
  arti.id      Pemakaian barang oleh penyewa untuk masa tertentu, dengan
               bayaran.
  termasuk.id  Sewa tenda untuk tiga malam.
  tidak_termasuk.id
               Penjualan tenda, karena barangnya berpindah pemilik.

sifat barang : rujukan Barang
  label.id     Barang yang disewa
  arti.id      Barang yang dipakai penyewa selama masa sewa.
  pribadi      tidak

sifat mulai : tanggal
  label.id     Mulai
  arti.id      Hari pertama masa sewa.
  pribadi      tidak

sifat selesai : tanggal
  label.id     Selesai
  arti.id      Hari barang dikembalikan. Hari ini tidak ikut dihitung.
  pribadi      tidak

sifat tarif_harian : angka (uang/lama_waktu, posisi)
  label.id     Tarif harian
  arti.id      Harga sewa barang untuk satu hari.
  pribadi      tidak

berlaku untuk Sewa:
  barang       wajib
  mulai        wajib
  selesai      wajib

berlaku untuk Barang:
  tarif_harian

bantu Sewa.masa : rentang
  aturan:
    rentang(ini.mulai, ini.selesai)

hitungan Sewa.total_bayar : angka (uang, bertambah), tertutup
  label.id     Total bayar
  arti.id      Tarif harian barang dikali banyaknya hari dalam masa sewa.
  pribadi      tidak
  aturan:
    ini.barang.tarif_harian × lama(ini.masa, hari)

syarat Sewa.tidak_bentrok
  label.id     Tidak bentrok
  arti.id      Satu barang tidak disewakan dua kali pada hari yang sama.
  pesan.id     Barang ini sudah disewa pada sebagian masa itu.
  aturan:
    banyaknya(semua(Sewa, s: s ≠ ini dan s.barang = ini.barang
                            dan ada(irisan(s.masa, ini.masa)))) = 0

contoh sewa_tiga_malam
  macam        hitung
  nama         Sewa tiga malam
  penjelasan   Tenda bertarif 50.000 sehari disewa dari 6 sampai 9 Oktober.
               Tiga malam, jadi totalnya 150.000.
  zona         WIB
  fakta        dicatat 6 Okt 2026 10.00
    tenda  jenis         Barang           berlaku 1 Okt 2026
    f1: tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    r1     jenis         Sewa             berlaku 6 Okt 2026
    r1     barang        tenda            berlaku 6 Okt 2026
    r1     mulai         6 Okt 2026       berlaku 6 Okt 2026
    r1     selesai       9 Okt 2026       berlaku 6 Okt 2026
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 6 Okt 2026 12.00
  hasil        150.000 IDR

contoh tarif_naik_sesudah_sewa
  macam        hitung
  nama         Tarif naik sesudah sewa dicatat
  penjelasan   Tarif naik menjadi 60.000 sejak 1 November. Sewa Oktober
               tetap memakai tarif yang berlaku pada T.
  zona         WIB
  fakta        sama dengan sewa_tiga_malam
    f2: tenda  tarif_harian  60.000 IDR/hari  berlaku 1 Nov 2026  dicatat 20 Okt 2026  mengganti f1
  tanya        r1.total_bayar   T: 6 Okt 2026   D: 21 Okt 2026
  hasil        150.000 IDR

contoh bentrok_satu_hari
  macam        tolak
  nama         Bentrok satu hari
  penjelasan   Tenda sudah dipesan untuk 10 sampai 13 Oktober. Sewa baru
               12 sampai 14 Oktober beririsan pada 12 Oktober.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    tenda  jenis    Barang        berlaku 1 Okt 2026
    r1     jenis    Sewa          berlaku 1 Okt 2026
    r1     barang   tenda         berlaku 1 Okt 2026
    r1     mulai    10 Okt 2026   berlaku 1 Okt 2026
    r1     selesai  13 Okt 2026   berlaku 1 Okt 2026
  aksi         dicatat 5 Okt 2026 15.00
    r2     jenis    Sewa          berlaku 5 Okt 2026
    r2     barang   tenda         berlaku 5 Okt 2026
    r2     mulai    12 Okt 2026   berlaku 5 Okt 2026
    r2     selesai  14 Okt 2026   berlaku 5 Okt 2026
  hasil        ditolak oleh tidak_bentrok, hal r2
```

Contoh terima dari tabel di 08 §4. Sesudah aksinya diterima, total sewa baru
ditanyakan: dua malam, 13 dan 14 Oktober.

```uniti
contoh bersambung_tanpa_bentrok
  macam        terima
  nama         Sewa bersambung tanpa bentrok
  penjelasan   Tenda sudah dipesan untuk 10 sampai 13 Oktober. Sewa baru
               mulai 13 Oktober, hari tenda dikembalikan, jadi tidak ada hari
               yang dipakai dua sewa. Sewa baru dua malam, 100.000.
  zona         WIB
  fakta        sama dengan bentrok_satu_hari
    tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026  dicatat 1 Okt 2026 09.00
  aksi         dicatat 5 Okt 2026 15.00
    r2     jenis    Sewa          berlaku 5 Okt 2026
    r2     barang   tenda         berlaku 5 Okt 2026
    r2     mulai    13 Okt 2026   berlaku 5 Okt 2026
    r2     selesai  15 Okt 2026   berlaku 5 Okt 2026
  hasil        diterima
  tanya        r2.total_bayar   T: 13 Okt 2026   D: 5 Okt 2026 16.00
  hasil        100.000 IDR
```

## Penyewaan: tarif berubah di tengah masa sewa

Dua kebijakan dari 06 §4, di modul terpisah yang memakai modul penyewaan.

```uniti
modul contoh/tarif@v1
  pakai rudi/penyewaan@v3
  pakai uniti/barang@v2

hitungan Sewa.total_bayar_a : angka (uang, bertambah), tertutup:
  pada(ini.masa, ini.barang.tarif_harian) × lama(ini.masa, hari)

hitungan Sewa.total_bayar_b : angka (uang, bertambah), tertutup:
  jumlah(riwayat(ini.barang.tarif_harian, dalam: ini.masa),
         r: r.nilai × lama(r.rentang, hari))

contoh tarif_pada_hari_mulai
  macam        hitung
  nama         Tarif pada hari mulai
  penjelasan   Tarif tenda 50.000 sehari, diganti 60.000 sejak 1 November.
               Sewa 29 Oktober sampai 3 November memakai tarif pada hari
               mulai: 5 × 50.000 = 250.000.
  zona         WIB
  fakta        dicatat 20 Okt 2026 09.00
    tenda      jenis         Barang           berlaku 1 Okt 2026
    f1: tenda  tarif_harian  50.000 IDR/hari  berlaku 1 Okt 2026
    f2: tenda  tarif_harian  60.000 IDR/hari  berlaku 1 Nov 2026  mengganti f1
    r1         jenis         Sewa             berlaku 20 Okt 2026
    r1         barang        tenda            berlaku 20 Okt 2026
    r1         mulai         29 Okt 2026      berlaku 20 Okt 2026
    r1         selesai       3 Nov 2026       berlaku 20 Okt 2026
  tanya        r1.total_bayar_a   T: 29 Okt 2026   D: 29 Okt 2026
  hasil        250.000 IDR

contoh tarif_setiap_hari
  macam        hitung
  nama         Tarif yang berlaku setiap hari
  penjelasan   Sewa yang sama memakai tarif yang berlaku pada setiap hari:
               3 × 50.000 + 2 × 60.000 = 270.000.
  zona         WIB
  fakta        sama dengan tarif_pada_hari_mulai
  tanya        r1.total_bayar_b   T: 29 Okt 2026   D: 29 Okt 2026
  hasil        270.000 IDR
```

## Klinik: tanggungan asuransi dengan plafon tahunan

Dari 06 §4, ditambah contoh tidak dapat dihitung dari 08 §4.

```uniti
modul contoh/klinik@v1

konsep Polis
konsep Klaim

sifat polis : rujukan Polis
sifat tanggal : tanggal
sifat jumlah : angka (uang, bertambah)
sifat mulai : tanggal
sifat selesai : tanggal
sifat plafon : angka (uang, posisi)

berlaku untuk Polis:
  mulai        wajib
  selesai      wajib
  plafon

berlaku untuk Klaim:
  polis        wajib
  tanggal      wajib
  jumlah       wajib

bantu Polis.pembayaran : kumpulan:
  lipat(semua(Klaim, k: k.polis = ini
                        dan k.tanggal dalam rentang(ini.mulai, ini.selesai)),
        urut: k: k.tanggal,
        awal: {sisa: ini.plafon, bayar: []},
        langkah: (a, k):
          misalkan b = terkecil(k.jumlah × 0,8, a.sisa)
          {sisa: a.sisa − b, bayar: tambah_akhir(a.bayar, {klaim: k, jumlah: b})}
  ).bayar

hitungan Klaim.dibayar : angka (uang, bertambah), tertutup:
  jumlah(ini.polis.pembayaran, b: jika b.klaim = ini maka b.jumlah selain itu 0)

contoh plafon_tinggal_sebagian
  macam        hitung
  nama         Plafon tinggal sebagian
  penjelasan   Tanggungan 80%, plafon 10.000.000 setahun. Klaim 5.000.000
               dan 6.000.000 sudah dibayar 4.000.000 dan 4.800.000. Klaim
               ketiga 3.000.000 hanya dibayar sisa plafonnya, 1.200.000.
  zona         WITA
  fakta        dicatat 20 Des 2026 09.00
    p1   jenis    Polis            berlaku 1 Jan 2026
    p1   mulai    1 Jan 2026       berlaku 1 Jan 2026
    p1   selesai  1 Jan 2027       berlaku 1 Jan 2026
    p1   plafon   10.000.000 IDR   berlaku 1 Jan 2026
    k1   jenis    Klaim            berlaku 3 Mar 2026
    k1   polis    p1               berlaku 3 Mar 2026
    k1   tanggal  3 Mar 2026       berlaku 3 Mar 2026
    k1   jumlah   5.000.000 IDR    berlaku 3 Mar 2026
    k2   jenis    Klaim            berlaku 12 Jun 2026
    k2   polis    p1               berlaku 12 Jun 2026
    k2   tanggal  12 Jun 2026      berlaku 12 Jun 2026
    k2   jumlah   6.000.000 IDR    berlaku 12 Jun 2026
    k3   jenis    Klaim            berlaku 7 Sep 2026
    k3   polis    p1               berlaku 7 Sep 2026
    k3   tanggal  7 Sep 2026       berlaku 7 Sep 2026
    k3   jumlah   3.000.000 IDR    berlaku 7 Sep 2026
    k4   jenis    Klaim            berlaku 2 Des 2026
    k4   polis    p1               berlaku 2 Des 2026
    k4   tanggal  2 Des 2026       berlaku 2 Des 2026
    k4   jumlah   1.000.000 IDR    berlaku 2 Des 2026
  tanya        k3.dibayar   T: 31 Des 2026   D: 31 Des 2026
  hasil        1.200.000 IDR

contoh klaim_pertama_penuh
  macam        hitung
  nama         Klaim pertama ditanggung penuh
  penjelasan   Klaim pertama 5.000.000 dibayar 80%, 4.000.000.
  zona         WITA
  fakta        sama dengan plafon_tinggal_sebagian
  tanya        k1.dibayar   T: 31 Des 2026   D: 31 Des 2026
  hasil        4.000.000 IDR

contoh plafon_habis
  macam        hitung
  nama         Plafon sudah habis
  penjelasan   Sesudah klaim ketiga, plafon habis. Klaim keempat dibayar 0.
  zona         WITA
  fakta        sama dengan plafon_tinggal_sebagian
  tanya        k4.dibayar   T: 31 Des 2026   D: 31 Des 2026
  hasil        0 IDR

contoh plafon_belum_dicatat
  macam        hitung
  nama         Plafon belum dicatat
  penjelasan   Polisnya belum punya plafon, jadi bagian klaim yang dibayar
               belum bisa dihitung. Hasilnya bukan 0.
  zona         WITA
  fakta        dicatat 20 Mar 2026 09.00
    p1   jenis    Polis            berlaku 1 Jan 2026
    p1   mulai    1 Jan 2026       berlaku 1 Jan 2026
    p1   selesai  1 Jan 2027       berlaku 1 Jan 2026
    k1   jenis    Klaim            berlaku 3 Mar 2026
    k1   polis    p1               berlaku 3 Mar 2026
    k1   tanggal  3 Mar 2026       berlaku 3 Mar 2026
    k1   jumlah   5.000.000 IDR    berlaku 3 Mar 2026
  tanya        k1.dibayar   T: 20 Mar 2026   D: 20 Mar 2026 12.00
  hasil        tidak dapat dihitung: nilai kosong
```

## Sekolah: peringkat kelas

Contoh dari lampiran A §4, ditambah Budi dan Dodi dari 06 §4.

```uniti
modul contoh/sekolah@v1

konsep Kelas
konsep Siswa
sifat kelas : rujukan Kelas
sifat nilai_rata : angka (posisi)

berlaku untuk Siswa:
  kelas        wajib
  nilai_rata

hitungan Siswa.peringkat : angka (posisi), tertutup:
  1 + banyaknya(semua(Siswa, s: s.kelas = ini.kelas
                               dan s.nilai_rata > ini.nilai_rata))

contoh nilai_sama
  macam        hitung
  nama         Dua siswa dengan nilai sama
  penjelasan   Budi 88, Ani dan Citra sama-sama 84,9, Dodi 70. Ani dan
               Citra sama-sama di peringkat 2, dan Dodi di peringkat 4.
  fakta        dicatat 1 Des 2026
    k7a    jenis       Kelas   berlaku 1 Jul 2026
    budi   jenis       Siswa   berlaku 1 Jul 2026
    budi   kelas       k7a     berlaku 1 Jul 2026
    budi   nilai_rata  88      berlaku 1 Des 2026
    ani    jenis       Siswa   berlaku 1 Jul 2026
    ani    kelas       k7a     berlaku 1 Jul 2026
    ani    nilai_rata  84,9    berlaku 1 Des 2026
    citra  jenis       Siswa   berlaku 1 Jul 2026
    citra  kelas       k7a     berlaku 1 Jul 2026
    citra  nilai_rata  84,9    berlaku 1 Des 2026
    dodi   jenis       Siswa   berlaku 1 Jul 2026
    dodi   kelas       k7a     berlaku 1 Jul 2026
    dodi   nilai_rata  70      berlaku 1 Des 2026
  tanya        citra.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        2

contoh nilai_tertinggi
  macam        hitung
  nama         Nilai tertinggi di kelas
  penjelasan   Tidak ada siswa yang nilainya di atas Budi.
  fakta        sama dengan nilai_sama
  tanya        budi.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        1

contoh sesudah_nilai_sama
  macam        hitung
  nama         Peringkat sesudah dua nilai sama
  penjelasan   Tiga siswa di atas Dodi, jadi Dodi di peringkat 4, bukan 3.
  fakta        sama dengan nilai_sama
  tanya        dodi.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        4
```

## Organisasi: persetujuan pembelian besar

Syarat `disetujui_bila_besar` dari 06 §2.12, dengan contoh tolak dari 08 §4
dan dua contoh terima. Di sini pelaku dan penyetuju justru yang diuji, jadi
aksinya tidak diringkas.

```uniti
modul contoh/organisasi@v1

konsep Orang
konsep Kontrak
konsep Pembelian

daftar Jabatan, tertutup
  label.id     Jabatan
  arti.id      Kedudukan seseorang dalam organisasi.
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

syarat Pembelian.disetujui_bila_besar:
  ini.total ≤ 10.000.000 IDR
  atau (ada(aksi_ini.penyetuju)
        dan aksi_ini.penyetuju ≠ aksi_ini.pelaku
        dan ada_yang(semua(Kontrak, k: k.karyawan = aksi_ini.penyetuju),
                     k: k.jabatan = manajer))

contoh disetujui_sendiri
  macam        tolak
  nama         Pembelian besar disetujui pelakunya sendiri
  penjelasan   Sari manajer, tetapi ia mencatat sekaligus menyetujui
               pembelian 12.000.000. Penyetujunya wajib orang lain.
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    sari   jenis     Orang     berlaku 2 Jan 2026
    budi   jenis     Orang     berlaku 2 Jan 2026
    ks     jenis     Kontrak   berlaku 2 Jan 2026
    ks     karyawan  sari      berlaku 2 Jan 2026
    ks     jabatan   manajer   berlaku 2 Jan 2026
    kb     jenis     Kontrak   berlaku 2 Jan 2026
    kb     karyawan  budi      berlaku 2 Jan 2026
    kb     jabatan   manajer   berlaku 2 Jan 2026
  aksi         dicatat 12 Okt 2026 09.00, pelaku sari, penyetuju sari
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     12.000.000 IDR   berlaku 12 Okt 2026
  hasil        ditolak oleh disetujui_bila_besar, hal p1, pada 12 Okt 2026

contoh disetujui_manajer_lain
  macam        terima
  nama         Pembelian besar disetujui manajer lain
  penjelasan   Sari mencatat pembelian 12.000.000, dan Budi, manajer lain,
               menyetujuinya.
  zona         WIB
  fakta        sama dengan disetujui_sendiri
  aksi         dicatat 12 Okt 2026 09.00, pelaku sari, penyetuju budi
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     12.000.000 IDR   berlaku 12 Okt 2026
  hasil        diterima

contoh pembelian_kecil
  macam        terima
  nama         Pembelian kecil tanpa penyetuju
  penjelasan   Pembelian 10.000.000 tepat, belum di atas batas, jadi tidak
               perlu disetujui.
  zona         WIB
  fakta        sama dengan disetujui_sendiri
  aksi         dicatat 12 Okt 2026 09.00, pelaku sari
    p1     jenis     Pembelian        berlaku 12 Okt 2026
    p1     total     10.000.000 IDR   berlaku 12 Okt 2026
  hasil        diterima
```
