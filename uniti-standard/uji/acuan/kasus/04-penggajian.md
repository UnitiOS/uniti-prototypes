# Penggajian

Kasus G1 sampai G3 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.D), ditulis dalam notasi acuan dengan inti dan pustaka hitung. Lapisan pajak
dan aturan lembur di sini adalah contoh isi, bukan ketentuan pajak atau
ketenagakerjaan.

## G1. Pajak penghasilan berlapis

Lapisan tarif dicatat sebagai fakta. Lapisan teratas tidak punya batas atas.

```uniti
modul kertas/g1@v1

konsep Karyawan
konsep TabelPajak
konsep LapisanTarif

sifat penghasilan_kena_pajak : angka (uang, posisi)
sifat tabel_pajak : rujukan TabelPajak
sifat tabel : rujukan TabelPajak
sifat batas_bawah : angka (uang, posisi)
sifat batas_atas : angka (uang, posisi)
sifat tarif : angka (posisi)

berlaku untuk Karyawan:
  penghasilan_kena_pajak
  tabel_pajak  wajib

berlaku untuk LapisanTarif:
  tabel        wajib
  batas_bawah  wajib
  batas_atas
  tarif        wajib

hitungan Karyawan.pajak_tahunan : angka (uang, bertambah), tertutup:
  misalkan pkp = ini.penghasilan_kena_pajak
  jumlah(semua(LapisanTarif, l: l.tabel = ini.tabel_pajak),
         l: terbesar(0, (jika ada(l.batas_atas) maka terkecil(pkp, l.batas_atas)
                         selain itu pkp) − l.batas_bawah) × l.tarif)

contoh pajak_tiga_lapisan
  macam        hitung
  nama         Pajak atas penghasilan 300 juta
  penjelasan   60 juta × 5% + 190 juta × 15% + 50 juta × 25% = 3.000.000 +
               28.500.000 + 12.500.000 = 44.000.000. Lapisan di atas 500 juta
               tidak terpakai.
  zona         WIB
  fakta        dicatat 2 Jan 2026 09.00
    tp    jenis        TabelPajak       berlaku 1 Jan 2026
    l1    jenis        LapisanTarif     berlaku 1 Jan 2026
    l1    tabel        tp               berlaku 1 Jan 2026
    l1    batas_bawah  0 IDR            berlaku 1 Jan 2026
    l1    batas_atas   60.000.000 IDR   berlaku 1 Jan 2026
    l1    tarif        5%               berlaku 1 Jan 2026
    l2    jenis        LapisanTarif     berlaku 1 Jan 2026
    l2    tabel        tp               berlaku 1 Jan 2026
    l2    batas_bawah  60.000.000 IDR   berlaku 1 Jan 2026
    l2    batas_atas   250.000.000 IDR  berlaku 1 Jan 2026
    l2    tarif        15%              berlaku 1 Jan 2026
    l3    jenis        LapisanTarif     berlaku 1 Jan 2026
    l3    tabel        tp               berlaku 1 Jan 2026
    l3    batas_bawah  250.000.000 IDR  berlaku 1 Jan 2026
    l3    batas_atas   500.000.000 IDR  berlaku 1 Jan 2026
    l3    tarif        25%              berlaku 1 Jan 2026
    l4    jenis        LapisanTarif     berlaku 1 Jan 2026
    l4    tabel        tp               berlaku 1 Jan 2026
    l4    batas_bawah  500.000.000 IDR  berlaku 1 Jan 2026
    l4    tarif        30%              berlaku 1 Jan 2026
    budi  jenis                   Karyawan          berlaku 1 Jan 2026
    budi  tabel_pajak             tp                berlaku 1 Jan 2026
    budi  penghasilan_kena_pajak  300.000.000 IDR   berlaku 1 Jan 2026
  tanya        budi.pajak_tahunan   T: 31 Des 2026   D: 31 Des 2026
  hasil        44.000.000 IDR
```

## G2. Lembur harian

Jam kerja dicatat sebagai lama waktu, sehingga batas 8 ditulis `8 jam`, dan
upah bersatuan IDR/jam.

```uniti
modul kertas/g2@v1

konsep Karyawan
konsep Kontrak
konsep Kehadiran

sifat kontrak : rujukan Kontrak
sifat upah_per_jam : angka (uang/lama_waktu, posisi)
sifat karyawan : rujukan Karyawan
sifat tanggal : tanggal
sifat jam : angka (lama_waktu, posisi)

berlaku untuk Karyawan:
  kontrak      wajib

berlaku untuk Kontrak:
  upah_per_jam wajib

berlaku untuk Kehadiran:
  karyawan     wajib
  tanggal      wajib
  jam          wajib

hitungan Karyawan.upah_lembur(periode) : angka (uang, bertambah), tertutup:
  jumlah(semua(Kehadiran, h: h.karyawan = ini dan h.tanggal dalam periode),
         h: terbesar(0, h.jam − 8 jam) × 1,5 × pada(h.tanggal, ini.kontrak.upah_per_jam))

contoh lembur_seminggu
  macam        hitung
  nama         Lembur seminggu
  penjelasan   Jam kerja 8, 10, 9, 8, 11. Lembur 0 + 2 + 1 + 0 + 3 = 6 jam;
               6 × 1,5 × 50.000 = 450.000.
  zona         WIB
  fakta        dicatat 9 Okt 2026 18.00
    budi  jenis         Karyawan          berlaku 1 Jan 2026
    budi  kontrak       kb                berlaku 1 Jan 2026
    kb    jenis         Kontrak           berlaku 1 Jan 2026
    kb    upah_per_jam  50.000 IDR/jam    berlaku 1 Jan 2026
    h1    jenis         Kehadiran         berlaku 5 Okt 2026
    h1    karyawan      budi              berlaku 5 Okt 2026
    h1    tanggal       5 Okt 2026        berlaku 5 Okt 2026
    h1    jam           8 jam             berlaku 5 Okt 2026
    h2    jenis         Kehadiran         berlaku 6 Okt 2026
    h2    karyawan      budi              berlaku 6 Okt 2026
    h2    tanggal       6 Okt 2026        berlaku 6 Okt 2026
    h2    jam           10 jam            berlaku 6 Okt 2026
    h3    jenis         Kehadiran         berlaku 7 Okt 2026
    h3    karyawan      budi              berlaku 7 Okt 2026
    h3    tanggal       7 Okt 2026        berlaku 7 Okt 2026
    h3    jam           9 jam             berlaku 7 Okt 2026
    h4    jenis         Kehadiran         berlaku 8 Okt 2026
    h4    karyawan      budi              berlaku 8 Okt 2026
    h4    tanggal       8 Okt 2026        berlaku 8 Okt 2026
    h4    jam           8 jam             berlaku 8 Okt 2026
    h5    jenis         Kehadiran         berlaku 9 Okt 2026
    h5    karyawan      budi              berlaku 9 Okt 2026
    h5    tanggal       9 Okt 2026        berlaku 9 Okt 2026
    h5    jam           11 jam            berlaku 9 Okt 2026
  tanya        budi.upah_lembur(rentang(5 Okt 2026, 12 Okt 2026))   T: 11 Okt 2026   D: 11 Okt 2026
  hasil        450.000 IDR
```

## G3. Gaji naik di tengah bulan

Gaji dijumlahkan dulu per bagian bulan, lalu dibulatkan sekali di akhir
dengan `bulatkan` dari pustaka.

```uniti
modul kertas/g3@v1
  pakai uniti/hitung@v0

konsep Karyawan
konsep Kontrak

sifat kontrak : rujukan Kontrak
sifat gaji_bulanan : angka (uang, posisi)

berlaku untuk Karyawan:
  kontrak      wajib

berlaku untuk Kontrak:
  gaji_bulanan wajib

hitungan Karyawan.gaji(bulan) : angka (uang, bertambah), tertutup:
  bulatkan(jumlah(riwayat(ini.kontrak.gaji_bulanan, dalam: bulan),
                  r: r.nilai × lama(irisan(r.rentang, bulan), hari)
                     ÷ lama(bulan, hari)),
           1 IDR, biasa)

contoh gaji_oktober
  macam        hitung
  nama         Gaji Oktober dengan kenaikan 16 Oktober
  penjelasan   9.000.000 × 15/31 + 9.300.000 × 16/31 = 4.354.838,709… +
               4.800.000 = 9.154.838,709…, dibulatkan menjadi 9.154.839.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    budi     jenis         Karyawan        berlaku 1 Jan 2026
    budi     kontrak       kb              berlaku 1 Jan 2026
    kb       jenis         Kontrak         berlaku 1 Jan 2026
    f1: kb   gaji_bulanan  9.000.000 IDR   berlaku 1 Jan 2026
    f2: kb   gaji_bulanan  9.300.000 IDR   berlaku 16 Okt 2026   mengganti f1
  tanya        budi.gaji(rentang(1 Okt 2026, 1 Nov 2026))   T: 31 Okt 2026   D: 1 Nov 2026
  hasil        9.154.839 IDR
```
