# Templat kartu

Status: draf

Templat untuk menulis kartu dalam bentuk lengkap, yaitu bentuk untuk modul
yang akan dibekukan (lampiran A §2.8, TULIS-17). Bagian yang wajib menurut
standar diberi tanda *wajib*. Bagian lain boleh ditulis atau ditinggalkan.

Tulisan di antara `‹ ›` diganti dengan isinya. Contoh yang sudah terisi ada di
[`kamus/`](kamus/).

Penghitung acuan memeriksa bagian yang wajib dengan
`python -m program.lengkap ‹berkas›`, dari folder `uji/acuan`.

## Kartu konsep

```
konsep ‹NamaKonsep›
  label.id     ‹nama untuk manusia›                      # wajib, KONSEP-1
  arti.id      ‹apa konsep ini, satu atau dua kalimat›   # wajib, KONSEP-1
  induk        ‹KonsepInduk›                             # paling banyak satu
  termasuk.id  ‹Domain›: ‹hal yang tergolong›            # wajib, minimal satu
  tidak_termasuk.id
               ‹Domain›: ‹hal yang mirip tetapi tidak tergolong, dan
               alasannya›                                # wajib, minimal satu
  mirip        ‹alamat lengkap atau IRI›                 # jembatan, boleh
  catatan.id   ‹keterangan tambahan›
```

Di kamus, yang termasuk dan yang tidak termasuk masing-masing diambil dari
minimal dua domain (KONSEP-2). Domainnya ditulis di awal kalimat, misalnya
"Klinik: …", supaya mudah diperiksa saat membaca.

## Kartu sifat

```
sifat ‹nama_sifat› : ‹jenis nilai›                       # wajib, KONSEP-3
  label.id     ‹nama untuk manusia›                      # wajib
  arti.id      ‹apa yang dinyatakan sifat ini›           # wajib
  pribadi      ‹ya atau tidak›                           # wajib [sementara]
  sama_persis  ‹alamat lengkap atau IRI›                 # jembatan, boleh
  catatan.id   ‹keterangan tambahan›
```

Jenis nilai ditulis di baris kepala: `teks`, `angka (‹besaran›, ‹arah›)`,
`ya_tidak`, `tanggal`, `saat`, `pilihan ‹Daftar›`, atau `rujukan ‹Konsep›`,
ditambah `, banyak` untuk sifat yang banyak nilainya (lampiran A §2.8).

## Kartu daftar pilihan

```
daftar ‹NamaDaftar›, ‹terbuka, tertutup, atau kode›
  label.id     ‹nama untuk manusia›                      # wajib, NILAI-19
  arti.id      ‹pilihan apa yang dimuat daftar ini›      # wajib, NILAI-19
  pilihan:
    ‹pilihan_pertama›
    ‹pilihan_kedua›
```

## Sifat hitungan

```
hitungan ‹Konsep›.‹nama›(‹parameter›) : ‹jenis nilai›, ‹terbuka atau tertutup›
  label.id     ‹nama untuk manusia›                      # wajib, HITUNG-4
  arti.id      ‹apa yang dihitung›                       # wajib
  pribadi      ‹ya atau tidak›                           # wajib [sementara]
  aturan:
    ‹ungkapan›
```

## Syarat

```
syarat ‹Konsep›.‹nama›
  label.id     ‹nama untuk manusia›                      # wajib, HITUNG-37
  arti.id      ‹apa yang dijaga›                         # wajib
  pesan.id     ‹kalimat untuk manusia bila ditolak›      # wajib
  aturan:
    ‹ungkapan ya/tidak›
```

## Bantu

```
bantu ‹nama›(‹parameter›) : ‹jenis hasil›
  arti.id      ‹apa yang dihasilkan›
  aturan:
    ‹ungkapan›
```

Bantu tidak punya bagian kartu yang wajib, tetapi tetap ditulis dalam bentuk
lengkap di modul yang akan dibekukan.
