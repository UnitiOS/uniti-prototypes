# Sekolah

Kasus E1 sampai E3 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md)
§4.H), ditulis dalam notasi acuan dengan inti dan pustaka hitung. E2 juga ada
di [`00-contoh-bentuk.md`](00-contoh-bentuk.md).

## E1. Nilai akhir berbobot

Uji kertas tidak menyebut dari mana nilai tugas, UTS, dan UAS dibaca. Di sini
ketiganya dicatat pada satu penilaian per siswa dan mata pelajaran.

```uniti
modul kertas/e1@v1
  pakai uniti/hitung@v1

konsep Siswa
konsep MataPelajaran
konsep Penilaian

sifat siswa : rujukan Siswa
sifat mapel : rujukan MataPelajaran
sifat tugas : angka (posisi)
sifat uts : angka (posisi)
sifat uas : angka (posisi)

berlaku untuk Penilaian:
  siswa        wajib
  mapel        wajib
  tugas
  uts
  uas

hitungan Siswa.nilai_akhir(mapel) : angka (posisi), tertutup:
  misalkan n = satu(semua(Penilaian, x: x.siswa = ini dan x.mapel = mapel))
  bulatkan(0,3 × n.tugas + 0,3 × n.uts + 0,4 × n.uas, 1, biasa)

contoh nilai_akhir_85
  macam        hitung
  nama         Nilai akhir dibulatkan
  penjelasan   0,3 × 85 + 0,3 × 78 + 0,4 × 90 = 84,9, dibulatkan menjadi 85.
  fakta        dicatat 20 Des 2026
    ani   jenis   Siswa           berlaku 1 Jul 2026
    mtk   jenis   MataPelajaran   berlaku 1 Jul 2026
    n1    jenis   Penilaian       berlaku 15 Des 2026
    n1    siswa   ani             berlaku 15 Des 2026
    n1    mapel   mtk             berlaku 15 Des 2026
    n1    tugas   85              berlaku 15 Des 2026
    n1    uts     78              berlaku 15 Des 2026
    n1    uas     90              berlaku 15 Des 2026
  tanya        ani.nilai_akhir(mtk)   T: 20 Des 2026   D: 20 Des 2026
  hasil        85
```

## E2. Peringkat kelas, dengan nilai sama

```uniti
modul kertas/e2@v1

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

contoh peringkat_budi
  macam        hitung
  nama         Nilai tertinggi
  penjelasan   Budi 88, Ani dan Citra 84,9, Dodi 70. Tidak ada yang di atas
               Budi.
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
  tanya        budi.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        1

contoh peringkat_ani
  macam        hitung
  nama         Nilai sama, peringkat sama: Ani
  penjelasan   Hanya Budi yang lebih tinggi dari Ani.
  fakta        sama dengan peringkat_budi
  tanya        ani.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        2

contoh peringkat_citra
  macam        hitung
  nama         Nilai sama, peringkat sama: Citra
  penjelasan   Citra sama dengan Ani, jadi juga peringkat 2.
  fakta        sama dengan peringkat_budi
  tanya        citra.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        2

contoh peringkat_dodi
  macam        hitung
  nama         Peringkat sesudah dua nilai sama
  penjelasan   Tiga siswa di atas Dodi, jadi Dodi di peringkat 4, bukan 3.
  fakta        sama dengan peringkat_budi
  tanya        dodi.peringkat   T: 1 Des 2026   D: 1 Des 2026
  hasil        4
```

## E3. Persentase kehadiran

Uji kertas hanya menulis angkanya. Di sini banyaknya pertemuan dan kehadiran
dicatat sebagai fakta, dan hasilnya ditulis sebagai persen.

```uniti
modul kertas/e3@v1
  pakai uniti/hitung@v1

konsep Siswa

sifat hadir : angka (posisi)
sifat pertemuan : angka (posisi)

berlaku untuk Siswa:
  hadir
  pertemuan

hitungan Siswa.persen_hadir : angka (posisi), tertutup:
  bulatkan(ini.hadir ÷ ini.pertemuan, 0,1%, biasa)

contoh hadir_90_dari_96
  macam        hitung
  nama         Hadir 90 dari 96 pertemuan
  penjelasan   90 ÷ 96 = 93,75%, dibulatkan ke 0,1% menjadi 93,8%.
  fakta        dicatat 20 Des 2026
    ani   jenis      Siswa   berlaku 1 Jul 2026
    ani   hadir      90      berlaku 20 Des 2026
    ani   pertemuan  96      berlaku 20 Des 2026
  tanya        ani.persen_hadir   T: 20 Des 2026   D: 20 Des 2026
  hasil        93,8%

contoh hadir_77_dari_80
  macam        hitung
  nama         Titik batas: tepat setengah, angka sebelumnya genap
  penjelasan   77 ÷ 80 = 96,25%. Pembulatan biasa menjauhi nol: 96,3%.
               Pembulatan ke genap akan memberi 96,2%, jadi contoh ini
               membedakan keduanya; 93,75% di atas tidak.
  fakta        dicatat 20 Des 2026
    budi  jenis      Siswa   berlaku 1 Jul 2026
    budi  hadir      77      berlaku 20 Des 2026
    budi  pertemuan  80      berlaku 20 Des 2026
  tanya        budi.persen_hadir   T: 20 Des 2026   D: 20 Des 2026
  hasil        96,3%
```
