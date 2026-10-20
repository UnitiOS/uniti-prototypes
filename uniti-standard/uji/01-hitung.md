# Uji kertas: aturan hitung

Status: draf
Macam: uji kertas
Dibuka: 2026-10-19

## 1. Tujuan

Membuktikan, sebelum `bentuk/06-aturan-hitung.md` ditulis, bahwa daftar operasi
hitung yang diusulkan ([`keputusan/0026`](../keputusan/0026-operasi-bertingkat.md))
cukup untuk kasus-kasus sulit dari kenyataan, dan menemukan apa yang masih
kurang.

Uji ini menjawab satu pertanyaan untuk setiap kasus: **bisakah ditulis dengan
daftar operasi, tanpa bahasa pemrograman bebas?**

## 2. Batas uji ini

Uji ini **belum membuktikan**:

1. **Kebenaran angka, sepenuhnya.** Hasil yang diharapkan di sini sudah
   dihitung ulang oleh agen AI yang terpisah, tanpa melihat aturan dan jawaban
   ([`periksa/01-hitung.md`](periksa/01-hitung.md)). Satu angka ternyata salah
   dan sudah diperbaiki. Pemeriksaan oleh akuntan manusia tetap dianjurkan
   sebelum kasus ini dipakai sebagai uji resmi.
2. **Skala.** Belum ada kasus yang dijalankan dengan data besar.
3. **Kesamaan antarimplementasi.** Belum ada aturan yang dijalankan oleh dua
   implementasi.

Ketiganya adalah langkah berikutnya (§7).

**Notasi di sini sementara.** Notasi acuan kini ditetapkan di
[`bentuk/06-aturan-hitung.md`](../bentuk/06-aturan-hitung.md) §2.4; uji ini
memakai bentuk yang lebih ringkas. Yang diuji adalah **operasinya**, bukan cara
penulisannya.

**Sudah dijalankan mesin.** Ke-38 kasus ditulis ulang dalam notasi acuan,
dengan inti dan pustaka hitung
([`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)), dan
dijalankan penghitung acuan di [`acuan/kasus/`](acuan/kasus/). Semuanya lulus.
Tulisan di bawah dibiarkan seperti semula; yang perlu diubah dicatat di
[`acuan/README.md`](acuan/README.md), langkah 4.

---

## 3. Operasi yang diuji

Daftar yang disetujui di [`keputusan/0026`](../keputusan/0026-operasi-bertingkat.md),
ditambah yang ternyata perlu selama uji. Tambahan itu ditandai **★** (lihat
§6).

| Golongan | Operasi | Tingkat |
|---|---|---|
| **Ambil** | `ini` (hal yang ditanya); `x.sifat`; ikuti rujukan `x.a.b`; `satuan(n)`; `T` (waktu berlaku yang ditanyakan) | 1 |
| | `aksi_ini.pelaku`, `aksi_ini.penyetuju` (hanya di syarat) | 1 |
| **Kumpulkan** | `semua(Konsep, x: kondisi)`: semua hal yang ada pada T dan memenuhi kondisi | 1 |
| | ★ `satu(kumpulan)`: satu-satunya anggota; selain itu tidak dapat dihitung | 1 |
| | ★ `tiap(kumpulan, x: …)`, `gabung(kumpulan, x: …)` (temuan T18) | 1 |
| **Ringkas** | `jumlah`, `banyaknya`, `terkecil`, `terbesar`, `rata`, `median`, `persentil` | 1 |
| | ★ `semua_benar`, `ada_yang` | 1 |
| | ★ `kelompokkan(kumpulan, menurut: …)`: kelompok berisi kunci dan anggota | 1 |
| **Hitung** | `+ − × ÷`; `pangkat`; `bulatkan(n, ke: …, cara: biasa / ke_atas / ke_bawah)` | 1 |
| | `bagi_habis(total, kumpulan, bobot: …, ke: …, sisa: terbesar / ke_awal / ke_akhir)` | 1 |
| **Waktu** | `selisih(a, b, satuan, konvensi)`; tanggal + lama | 1 |
| | `rentang(a, b)`: ★ setengah terbuka, dari a sampai sebelum b | 1 |
| | `deret(rentang, langkah)`, `irisan(r1, r2)`, `lama(r, satuan)`, `dalam` | 1 |
| | ★ `pada(t, …)`: ungkapan dibaca pada waktu berlaku t | 1 |
| | ★ `riwayat(x.sifat, dalam: r)`: nilai-nilai yang berlaku selama r, masing-masing dengan rentangnya | 1 |
| **Pilih** | `jika … maka … selain itu …`; perbandingan; `dan`, `atau`, `bukan`; `ada(…)` | 1 |
| | ★ `misalkan nama = …`; `tidak_dapat_dihitung(…)` (temuan T18) | 1 |
| **Satuan** | `ubah(n, ke: satuan, kurs: …)` | 1 |
| **Nilai antara** | ★ rekaman `{a: …, b: …}`, `r dengan a = …`, kumpulan `[…]`, `tambah_akhir` | 1 |
| **Syarat** | `sebelum(…)`: nilai sebelum aksi yang sedang diperiksa | 1 |
| **Urut dan lipat** | `lipat(kumpulan, urut: …, awal: …, langkah: (keadaan, x): …)` | 2 |
| **Rekursi terbatas** | sifat hitungan yang memakai dirinya sendiri pada hal **lain** yang dirujuk; berhenti dan melapor bila berputar | 3 |

Bentuk penulisan:

```
hitungan Konsep.nama : jenis nilai (besaran, arah):
  ungkapan

hitungan Konsep.nama(parameter) : …           ← hitungan dengan parameter
bantu Konsep.nama : …                          ← hasil antara, tidak dibaca sebagai sifat
syarat Konsep.nama:
  ungkapan ya/tidak
sumbangan modul ke Konsep.nama:
  ungkapan                                     ← untuk hitungan terbuka
```

---

## 4. Kasus

38 kasus dari 12 domain. Setiap kasus memakai susunan yang sama: fakta, aturan,
hasil yang diharapkan, dan operasi yang dipakai.

### A. Keuangan dan akuntansi

#### K1. Saldo kas, dan pembacaan pada dua waktu · tingkat 1

**Fakta.** Kas utama:

| Kejadian | Tanggal | Jumlah | Dicatat |
|---|---|---|---|
| Penerimaan | 1 Okt | 5.000.000 | 1 Okt |
| Pengeluaran | 3 Okt | 1.200.000 | **8 Okt** (terlambat dicatat) |
| Penerimaan | 5 Okt | 750.000 | 5 Okt |
| Pengeluaran | 9 Okt | 300.000 | 9 Okt |

`Penerimaan.jumlah` berarah **bertambah**; `Pengeluaran.jumlah` berarah
**berkurang**. Fakta tentang sebuah kejadian berlaku sejak tanggal kejadiannya.

**Aturan.**
```
hitungan Kas.saldo : angka (uang, posisi):
  jumlah(semua(Penerimaan, p: p.kas = ini), p: p.jumlah)
  − jumlah(semua(Pengeluaran, k: k.kas = ini), k: k.jumlah)
```

**Hasil yang diharapkan.**

| Ditanya | T (berlaku) | D (diketahui per) | Saldo |
|---|---|---|---|
| Saldo 6 Okt, menurut catatan 7 Okt | 6 Okt | 7 Okt | 5.750.000 |
| Saldo 6 Okt, menurut catatan 8 Okt | 6 Okt | 8 Okt | 4.550.000 |
| Saldo 10 Okt | 10 Okt | 10 Okt | 4.250.000 |

**Operasi.** semua, jumlah, −. Tidak ada saringan tanggal: pembacaan pada T
sudah membuang kejadian yang belum terjadi.

**Catatan.** Mesin bisa memeriksa arah: yang bertambah dijumlahkan, yang
berkurang dikurangkan. Aturan yang menjumlahkan keduanya dilaporkan.

#### K2. Pendapatan dalam rupiah dari beberapa mata uang · tingkat 1

**Fakta.**
- Penjualan: 3 Okt 100 USD; 7 Okt 50 USD; 8 Okt 1.000.000 IDR; 30 Sep 10 USD.
- Kurs USD ke IDR: 16.200 berlaku sejak 1 Okt; diganti 16.300 sejak 5 Okt.
  Tidak ada kurs sebelum 1 Okt.

**Aturan.**
```
hitungan Organisasi.pendapatan(periode) : angka (uang, bertambah):
  jumlah(semua(Penjualan, p: p.tanggal dalam periode),
         p: ubah(p.harga, ke: IDR,
                 kurs: pada(p.tanggal,
                            satu(semua(Kurs, k: k.dari = satuan(p.harga)
                                            dan k.ke = IDR)).nilai)))
```

**Hasil yang diharapkan.**
- Oktober: 100 × 16.200 + 50 × 16.300 + 1.000.000 = **3.435.000 IDR**.
- September: **tidak dapat dihitung**, alasan "kurs USD ke IDR pada 30 Sep
  belum ada".

**Operasi.** semua, dalam, ubah, pada, satu, jumlah.

**Catatan.** `ubah` dari IDR ke IDR tidak memerlukan kurs. Satu bagian yang
tidak dapat dihitung membuat seluruh hasil tidak dapat dihitung, beserta
alasannya.

#### K3. Jurnal harus seimbang · tingkat 1

**Aturan.**
```
syarat Jurnal.seimbang:
  jumlah(semua(BarisJurnal, b: b.jurnal = ini), b: b.debit)
  = jumlah(semua(BarisJurnal, b: b.jurnal = ini), b: b.kredit)
```

**Hasil yang diharapkan.**
- Terima: debit kas 1.110.000; kredit pendapatan 1.000.000, kredit PPN
  110.000.
- Tolak: debit kas 1.110.000; kredit pendapatan 1.000.000, kredit PPN 100.000.
  Penolakan menyebut syarat `Jurnal.seimbang`.

#### K4. Penyusutan garis lurus · tingkat 1

**Fakta.** Aset: harga 12.000.000, nilai sisa 0, umur 36 bulan, mulai dipakai
1 Jan 2026.

**Aturan.**
```
bantu Aset.penyusutan : kumpulan {periode, jumlah}:
  bagi_habis(ini.harga − ini.nilai_sisa,
             deret(rentang(ini.mulai_pakai, ini.mulai_pakai + ini.umur),
                   langkah: 1 bulan),
             bobot: 1, ke: 1 IDR, sisa: ke_akhir)

hitungan Aset.akumulasi_penyusutan : angka (uang, posisi):
  jumlah(ini.penyusutan, b: jika b.periode.mulai ≤ T maka b.jumlah selain itu 0)

hitungan Aset.nilai_buku : angka (uang, posisi):
  ini.harga − ini.akumulasi_penyusutan
```

**Hasil yang diharapkan.**
- 12.000.000 ÷ 36 = 333.333,33…, jadi bulan 1–35 masing-masing 333.333 dan
  bulan 36 sebesar 333.345.
- Akumulasi per 31 Mar 2026: **999.999**.
- Nilai buku per 30 Jun 2026: **10.000.002**.

**Catatan.** Ke mana sisa pembulatan diberikan (bulan terakhir, bulan pertama,
atau tersebar) adalah pilihan isi, dan **harus** dinyatakan. Begitu pula kapan
satu bulan diakui: di sini penuh sejak tanggal 1-nya, bukan setelah bulan itu
selesai. Dua akuntan bisa
memilih cara berbeda; standar memastikan pilihannya tertulis.

#### K5. Alokasi biaya menurut luas · tingkat 1

**Fakta.** Sewa gedung Oktober 10.000.000. Luas departemen A 120 m², B 80 m², C
100 m².

**Aturan.**
```
bantu Biaya.alokasi : kumpulan {departemen, jumlah}:
  bagi_habis(ini.jumlah, semua(Departemen), bobot: d: d.luas,
             ke: 1 IDR, sisa: terbesar)
```

**Hasil yang diharapkan.** A **4.000.000**; B **2.666.667**; C **3.333.333**.
Jumlahnya tepat 10.000.000. Sisa 1 rupiah diberikan ke B, karena pecahannya
(0,67) paling besar.

**Catatan.** Tanpa `bagi_habis`, tiga angka yang dibulatkan sendiri-sendiri
berjumlah 9.999.999 atau 10.000.001. Ini kesalahan yang sangat umum.

#### K6. Pengakuan pendapatan bertahap · tingkat 1

**Fakta.** Kontrak layanan 10.000.000 untuk 12 bulan, 1 Feb 2026 sampai 31 Jan
2027.

**Aturan.** Sama seperti K4: `deret` bulanan, `bagi_habis` dengan sisa ke
akhir, lalu dijumlahkan untuk periode yang sudah dimulai pada T.

**Hasil yang diharapkan.**
- Per bulan 833.333; bulan terakhir 833.337.
- Diakui per 30 Jun 2026 (Februari s.d. Juni): **4.166.665**.
- Belum diakui per 30 Jun 2026: **5.833.335**. Angka ini adalah pendapatan
  diterima di muka bila seluruh kontrak sudah dibayar di depan.

### B. Persediaan

#### P1. Stok tersedia dari tiga modul · tingkat 1

**Fakta.** Tenda T4: diterima 10 (1 Okt, modul pembelian); dijual 3 (4 Okt,
modul penjualan); disewa 2 untuk 5–8 Okt (modul penyewaan milik Rudi).

**Aturan.**
```
hitungan uniti/persediaan/Barang.tersedia : angka (posisi), terbuka:
  jumlah(sumbangan)

sumbangan pembelian ke Barang.tersedia:
  jumlah(semua(Penerimaan, p: p.barang = ini), p: p.jumlah)
sumbangan penjualan ke Barang.tersedia:
  − jumlah(semua(Penjualan, j: j.barang = ini), j: j.jumlah)
sumbangan rudi/penyewaan ke Barang.tersedia:
  − jumlah(semua(Sewa, s: s.barang = ini dan T dalam s.masa), s: s.jumlah)
```

**Hasil yang diharapkan.** Per 6 Okt: 10 − 3 − 2 = **5**. Per 9 Okt: **7**.

**Catatan.** Organisasi yang tidak memasang modul Rudi mendapat 7 untuk
kedua tanggal itu. Satu penerimaan yang dicatat dua kali di dua modul
berbeda tetap akan terhitung dua kali. Itu masalah data, bukan bentuk, dan
tidak bisa dicegah oleh aturan apa pun.

#### P2. Harga pokok dengan FIFO · tingkat 2

**Fakta.** Masuk 1 Okt 10 @100.000; masuk 5 Okt 10 @120.000; keluar 7 Okt 15;
keluar 9 Okt 3.

**Aturan.**
```
bantu Barang.fifo : rekaman {lapisan, hpp}:
  lipat(semua(Mutasi, m: m.barang = ini),
        urut: m.tanggal,
        awal: {lapisan: [], hpp: 0},
        langkah: (k, m):
          jika m.jenis = masuk
          maka k dengan lapisan = tambah_akhir(k.lapisan,
                                              {jumlah: m.jumlah, harga: m.harga})
          selain itu keluarkan(k, m.jumlah))

bantu keluarkan(k, n) : rekaman {lapisan, hpp}:
  misalkan h = lipat(k.lapisan,
                     awal: {perlu: n, lapisan: [], hpp: k.hpp},
                     langkah: (a, l):
                       misalkan ambil = terkecil(l.jumlah, a.perlu)
                       { perlu: a.perlu − ambil,
                         hpp: a.hpp + ambil × l.harga,
                         lapisan: jika l.jumlah > ambil
                                  maka tambah_akhir(a.lapisan,
                                         l dengan jumlah = l.jumlah − ambil)
                                  selain itu a.lapisan })
  jika h.perlu > 0 maka tidak_dapat_dihitung("stok tidak cukup")
  selain itu {lapisan: h.lapisan, hpp: h.hpp}

hitungan Barang.hpp : angka (uang, bertambah):  ini.fifo.hpp
hitungan Barang.nilai_persediaan : angka (uang, posisi):
  jumlah(ini.fifo.lapisan, l: l.jumlah × l.harga)
```

**Hasil yang diharapkan.**
- Keluar 7 Okt: 10 × 100.000 + 5 × 120.000 = 1.600.000.
- Keluar 9 Okt: 3 × 120.000 = 360.000.
- HPP per 10 Okt: **1.960.000**. Nilai persediaan per 10 Okt: 2 × 120.000 =
  **240.000**. Pemeriksaan: 2.200.000 − 1.960.000 = 240.000.

**Catatan.** Bila dua mutasi punya tanggal yang sama, urutannya ditentukan
pemecah seri baku: waktu berlaku, lalu waktu dicatat, lalu identitas. Tanpa
itu, dua implementasi bisa memberi HPP yang berbeda.

#### P3. Harga pokok rata-rata bergerak · tingkat 2

**Fakta.** Masuk 10 @100.000; masuk 10 @120.000; keluar 15; masuk 5 @130.000;
keluar 3.

**Aturan.** `lipat` dengan keadaan `{jumlah, nilai, hpp}`. Masuk menambah
jumlah dan nilai. Keluar n: hpp bertambah `nilai × n ÷ jumlah`, lalu nilai dan
jumlah dikurangi.

**Hasil yang diharapkan.**

| Langkah | Jumlah | Nilai | Rata-rata | HPP |
|---|---|---|---|---|
| masuk 10 @100.000 | 10 | 1.000.000 | 100.000 | 0 |
| masuk 10 @120.000 | 20 | 2.200.000 | 110.000 | 0 |
| keluar 15 | 5 | 550.000 | 110.000 | 1.650.000 |
| masuk 5 @130.000 | 10 | 1.200.000 | 120.000 | 1.650.000 |
| keluar 3 | 7 | 840.000 | 120.000 | **2.010.000** |

**Catatan.** Di sini rata-ratanya kebetulan bulat. Pada umumnya `nilai ÷
jumlah` menghasilkan pecahan tak berujung, misalnya 1.000.000 ÷ 3. Lihat temuan
T8.

#### P4. Stok tidak boleh negatif, termasuk sewa yang akan datang · tingkat 1

**Aturan.**
```
syarat Sewa.barang_cukup:
  semua_benar(deret(ini.masa, langkah: 1 hari),
              h: pada(h, ini.barang.tersedia) ≥ 0)
```

**Hasil yang diharapkan.**
- Terima: tersedia 5 setiap hari; sewa baru 2 unit untuk 20–22 Okt.
- Tolak: tersedia 1 pada 21 Okt (karena sewa lain); sewa baru 2 unit untuk
  20–22 Okt. Penolakan menyebut syarat `Sewa.barang_cukup` dan tanggal 21 Okt.

**Catatan.** Sewa yang dipesan untuk masa depan harus diperiksa untuk **setiap
hari** masanya, bukan hanya hari ini. Bentuknya bisa menulisnya; biayanya
sebanding dengan panjang masa sewa. Implementasi boleh mempercepatnya selama
hasilnya sama.

### C. Penyewaan

#### S1. Total bayar · tingkat 1

```
hitungan Sewa.total_bayar : angka (uang, bertambah):
  ini.barang.tarif_harian × lama(ini.masa, hari)
```
Tarif 50.000, masa 6–9 Okt (tiga malam): **150.000**.

#### S2. Tarif berubah di tengah masa sewa · tingkat 1

**Fakta.** Tarif tenda 50.000, diganti 60.000 sejak 1 Nov. Sewa 29 Okt – 3 Nov
(5 hari).

**Dua kebijakan, keduanya bisa ditulis:**
```
# Kebijakan A: tarif pada hari mulai
hitungan Sewa.total_bayar_a : angka (uang, bertambah):
  pada(ini.masa.mulai, ini.barang.tarif_harian) × lama(ini.masa, hari)

# Kebijakan B: tarif yang berlaku setiap hari
hitungan Sewa.total_bayar_b : angka (uang, bertambah):
  jumlah(riwayat(ini.barang.tarif_harian, dalam: ini.masa),
         r: r.nilai × lama(irisan(r.rentang, ini.masa), hari))
```

**Hasil yang diharapkan.** A: 5 × 50.000 = **250.000**. B: 3 × 50.000 + 2 ×
60.000 = **270.000**.

**Catatan.** Standar tidak memilih kebijakan. Standar memastikan kebijakan
mana pun bisa ditulis dengan jelas.

#### S3. Barang yang sama tidak bisa disewa bersamaan · tingkat 1

```
syarat Sewa.tidak_bentrok:
  banyaknya(semua(Sewa, s: s ≠ ini dan s.barang = ini.barang
                          dan ada(irisan(s.masa, ini.masa)))) = 0
```
Tenda unik disewa 10–13 Okt.
- Sewa 12–14 Okt: **ditolak**, karena irisannya 12 Okt.
- Sewa 13–15 Okt: **diterima**, karena rentang setengah terbuka: sewa pertama
  berakhir sebelum 13 Okt.

#### S4. Denda keterlambatan bertingkat · tingkat 1

```
hitungan Sewa.denda : angka (uang, bertambah):
  misalkan telat = terbesar(0, selisih(ini.janji_kembali, ini.kembali, hari))
  terkecil(150.000,
           terkecil(telat, 3) × 10.000 + terbesar(telat − 3, 0) × 20.000)
```
Telat 6 hari: 30.000 + 60.000 = **90.000**. Telat 12 hari: 30.000 + 180.000 =
210.000, dibatasi menjadi **150.000**.

### D. Penggajian

#### G1. Pajak penghasilan berlapis · tingkat 1

**Fakta.** Lapisan tarif (contoh, dicatat sebagai fakta): 0–60 juta 5%; 60–250
juta 15%; 250–500 juta 25%; di atas 500 juta 30%. Penghasilan kena pajak
300.000.000.

```
hitungan Karyawan.pajak_tahunan : angka (uang, bertambah):
  misalkan pkp = ini.penghasilan_kena_pajak
  jumlah(semua(LapisanTarif, l: l.tabel = ini.tabel_pajak),
         l: terbesar(0, (jika ada(l.batas_atas) maka terkecil(pkp, l.batas_atas)
                         selain itu pkp) − l.batas_bawah) × l.tarif)
```
60 juta × 5% + 190 juta × 15% + 50 juta × 25% = 3.000.000 + 28.500.000 +
12.500.000 = **44.000.000**.

**Catatan.** Karena lapisan tarif adalah fakta, tarif yang berubah tahun depan
dicatat sebagai penggantian. Hitungan untuk tahun lalu tetap memakai tarif
lama.

#### G2. Lembur harian · tingkat 1

**Fakta.** Upah 50.000 per jam. Jam kerja seminggu: 8, 10, 9, 8, 11.

```
hitungan Karyawan.upah_lembur(periode) : angka (uang, bertambah):
  jumlah(semua(Kehadiran, h: h.karyawan = ini dan h.tanggal dalam periode),
         h: terbesar(0, h.jam − 8) × 1,5 × pada(h.tanggal, ini.kontrak.upah_per_jam))
```
Lembur 0 + 2 + 1 + 0 + 3 = 6 jam; 6 × 1,5 × 50.000 = **450.000**.

**Catatan.** `pada(h.tanggal, …)` membuat upah yang naik di tengah minggu
langsung terhitung benar untuk hari-hari sesudahnya.

#### G3. Gaji naik di tengah bulan · tingkat 1

**Fakta.** Gaji 9.000.000 per bulan, diganti 9.300.000 sejak 16 Okt. Prorata
menurut hari kalender (Oktober 31 hari).

```
hitungan Karyawan.gaji(bulan) : angka (uang, bertambah):
  bulatkan(jumlah(riwayat(ini.kontrak.gaji_bulanan, dalam: bulan),
                  r: r.nilai × lama(irisan(r.rentang, bulan), hari)
                     ÷ lama(bulan, hari)),
           ke: 1 IDR, cara: biasa)
```
9.000.000 × 15/31 + 9.300.000 × 16/31 = 4.354.838,709… + 4.800.000 =
9.154.838,709… → **9.154.839**.

**Catatan.** 135.000.000 ÷ 31 tidak bisa ditulis sebagai desimal yang
berujung. Lihat temuan T8.

### E. Langganan

#### L1. Naik paket di tengah periode · tingkat 1

**Fakta.** Paket Dasar 300.000 per bulan, paket Pro 600.000 per bulan.
Naik ke Pro pada 16 Nov. November 30 hari, dan 300.000 sudah ditagih pada
1 Nov.

```
hitungan Langganan.biaya(periode) : angka (uang, bertambah):
  jumlah(riwayat(ini.paket, dalam: periode),
         r: r.nilai.harga_bulanan × lama(irisan(r.rentang, periode), hari)
            ÷ lama(periode, hari))
```
15/30 × 300.000 + 15/30 × 600.000 = **450.000**. Kekurangan tagihan:
**150.000**.

#### L2. Harga pemakaian berlapis · tingkat 1

**Fakta.** 1.000 panggilan pertama gratis; panggilan ke-1.001 s.d. 10.000 @5;
di atas 10.000 @3. Pemakaian 25.000.

**Aturan.** Sama persis dengan G1, hanya isinya berbeda.

**Hasil yang diharapkan.** 9.000 × 5 + 15.000 × 3 = **90.000**.

**Catatan.** Satu pola, dua domain (pajak dan langganan). Inilah yang
dimaksud dibangun dari balok, bukan dari pola bisnis.

### F. Pinjaman

#### J1. Bunga majemuk · tingkat 1

```
hitungan Pinjaman.nilai_akhir : angka (uang, posisi):
  bulatkan(ini.pokok × pangkat(1 + ini.bunga_bulanan, ini.tenor_bulan),
           ke: 1 IDR, cara: biasa)
```
10.000.000 × 1,01¹² = 11.268.250,30… → **11.268.250**.

#### J2. Bunga harian atas saldo yang berubah · tingkat 1

**Fakta.** Saldo pinjaman 10.000.000 sejak 1 Okt; dibayar 2.000.000 pada 11 Okt.
Bunga 12% per tahun, hari aktual dibagi 365.

```
hitungan Pinjaman.bunga(periode) : angka (uang, bertambah):
  bulatkan(jumlah(deret(periode, langkah: 1 hari),
                  h: pada(h, ini.saldo) × ini.bunga_tahunan ÷ 365),
           ke: 1 IDR, cara: biasa)
```
(10.000.000 × 10 + 8.000.000 × 21) × 0,12 ÷ 365 = 88.109,589… → **88.110**.

**Catatan.** `ini.saldo` adalah sifat hitungan. Membacanya untuk setiap hari
memang benar tetapi mahal. Implementasi boleh menghitung hanya pada hari-hari
saldonya berubah, selama hasilnya sama.

#### J3. Pembayaran untuk cicilan tertua lebih dulu · tingkat 2

**Fakta.** Cicilan C1, C2, C3 masing-masing 1.000.000, jatuh tempo 1 Sep, 1 Okt,
1 Nov. Pembayaran 1.500.000 (5 Okt) dan 800.000 (20 Okt). Kebijakannya: yang
tertua lebih dulu.

**Aturan.** `lipat` atas pembayaran menurut tanggal. Setiap pembayaran
dibagikan dengan `lipat` di dalamnya, atas cicilan menurut jatuh tempo.

**Hasil yang diharapkan.** Sesudah pembayaran pertama: C1 lunas, C2 sisa
500.000. Sesudah pembayaran kedua: C2 lunas, C3 sisa **700.000**.

**Catatan.** Kebijakan di sini mengizinkan cicilan yang belum jatuh tempo
ikut dilunasi, seperti C3. Kebijakan lain ditulis dengan aturan lain.
Bila staf atau pelanggan **memilih** cicilan mana yang dibayar,
itu **penetapan**, dan dicatat sebagai fakta, bukan dihitung.

### G. Klinik

#### C1. Tanggungan asuransi dengan plafon tahunan · tingkat 2

**Fakta.** Tanggungan 80%, plafon 10.000.000 per tahun. Klaim tahun 2026:
5.000.000 (Feb), 6.000.000 (Mei), 3.000.000 (Agu), 1.000.000 (Okt).

**Aturan.** `lipat` atas klaim menurut tanggal, dengan keadaan `sisa_plafon`.
Setiap klaim dibayar `terkecil(80% × klaim, sisa_plafon)`.

**Hasil yang diharapkan.** 4.000.000; 4.800.000; **1.200.000** (sisa plafon);
**0**.

#### C2. Waktu tunggu pasien · tingkat 1

```
hitungan Klinik.waktu_tunggu_median(periode) : angka (lama waktu, posisi):
  median(semua(Kunjungan, k: k.tanggal dalam periode),
         k: selisih(k.datang, k.dipanggil, menit))
```
Waktu tunggu 10, 25, 15, 40, 20 menit: rata-rata **22 menit**, median **20
menit**.

### H. Sekolah

#### E1. Nilai akhir berbobot · tingkat 1

```
hitungan Siswa.nilai_akhir(mapel) : angka (posisi):
  bulatkan(0,3 × tugas + 0,3 × uts + 0,4 × uas, ke: 1, cara: biasa)
```
0,3 × 85 + 0,3 × 78 + 0,4 × 90 = 84,9 → **85**.

#### E2. Peringkat kelas, dengan nilai sama · tingkat 1

```
hitungan Siswa.peringkat : angka (posisi):
  1 + banyaknya(semua(Siswa, s: s.kelas = ini.kelas
                               dan s.nilai_rata > ini.nilai_rata))
```
Budi 88; Ani 84,9; Citra 84,9; Dodi 70 → Budi **1**, Ani **2**, Citra **2**,
Dodi **4**.

**Catatan.** Tidak perlu operasi "urutkan". Peringkat ditulis sebagai "berapa
yang lebih tinggi", sehingga nilai yang sama mendapat peringkat yang sama
dengan sendirinya.

#### E3. Persentase kehadiran · tingkat 1

90 hadir dari 96 pertemuan = 93,75% → dibulatkan ke 0,1 → **93,8%**.

### I. Manufaktur

#### M1. Kebutuhan bahan dari susunan bertingkat · tingkat 3

**Fakta.** Sepeda = 1 rangka + 2 roda. Rangka = 4 pipa. Roda = 1 ban + 32
jari-jari. Perintah produksi: 10 sepeda.

```
bantu Barang.bahan_dasar : kumpulan {barang, jumlah}:
  misalkan baris = semua(BarisBOM, b: b.induk = ini)
  jika banyaknya(baris) = 0
  maka [{barang: ini, jumlah: 1}]
  selain itu tiap(kelompokkan(
                    gabung(baris, b: kalikan(b.komponen.bahan_dasar, b.jumlah)),
                    menurut: x: x.barang),
                  g: {barang: g.kunci, jumlah: jumlah(g.anggota, x: x.jumlah)})

bantu kalikan(daftar, n) : kumpulan {barang, jumlah}:
  tiap(daftar, x: x dengan jumlah = x.jumlah × n)

bantu PerintahProduksi.kebutuhan : kumpulan {barang, jumlah}:
  kalikan(ini.produk.bahan_dasar, ini.jumlah)

hitungan PerintahProduksi.kebutuhan_bahan(barang) : angka (posisi):
  jumlah(ini.kebutuhan, x: jika x.barang = barang maka x.jumlah selain itu 0)
```
Per sepeda: 4 pipa, 2 ban, 64 jari-jari. Untuk 10 sepeda: **40 pipa, 20 ban,
640 jari-jari**.

**Catatan.** Bila suatu saat roda dicatat membutuhkan sepeda, hasilnya **tidak
dapat dihitung: putaran** (sepeda → roda → sepeda), bukan macet.

#### M2. Biaya standar bertingkat · tingkat 3

```
hitungan Barang.biaya_standar : angka (uang, posisi):
  ini.biaya_sendiri
  + jumlah(semua(BarisBOM, b: b.induk = ini),
           b: b.jumlah × b.komponen.biaya_standar)
```
Pipa 50.000; ban 80.000; jari-jari 2.000; ongkos rakit roda 20.000, rangka
100.000, sepeda 150.000.
- Roda: 80.000 + 32 × 2.000 + 20.000 = 164.000.
- Rangka: 4 × 50.000 + 100.000 = 300.000.
- Sepeda: 300.000 + 2 × 164.000 + 150.000 = **778.000**.

### J. Organisasi dan tata kelola

#### O1. Biaya menurut bagan organisasi · tingkat 3

```
hitungan Unit.biaya_total(periode) : angka (uang, bertambah):
  ini.biaya_langsung(periode)
  + jumlah(semua(Unit, u: u.induk_unit = ini), u: u.biaya_total(periode))
```
Perusahaan (5 juta) membawahi Penjualan (10 juta) dan Gudang (15 juta).
Penjualan membawahi Toko A (25 juta) dan Toko B (30 juta).
- Penjualan: **65 juta**.
- Perusahaan: 5 + 65 + 15 = **85 juta**.

#### O2. Pembelian besar perlu persetujuan manajer · tingkat 1

```
syarat Pembelian.disetujui_bila_besar:
  ini.total ≤ 10.000.000
  atau (ada(aksi_ini.penyetuju)
        dan aksi_ini.penyetuju ≠ aksi_ini.pelaku
        dan ada_yang(semua(Kontrak, k: k.karyawan = aksi_ini.penyetuju),
                     k: k.jabatan = manajer))
```

**Hasil yang diharapkan.**

| Pembelian | Penyetuju | Hasil |
|---|---|---|
| 8.000.000 | tidak ada | diterima |
| 12.000.000 | tidak ada | ditolak |
| 12.000.000 | Budi (staf) | ditolak |
| 12.000.000 | Sari (manajer) | diterima |
| 12.000.000 | Sari, padahal Sari juga pelakunya | ditolak |

**Catatan.** "Izin" yang di PoC dianggap mesin hitung sendiri ternyata cukup
ditulis sebagai syarat yang membaca asal-usul aksi.

#### O3. Perpindahan status yang diizinkan · tingkat 1

```
syarat Dokumen.status_berurutan:
  bukan ada(sebelum(ini.status))
  atau sebelum(ini.status) = ini.status
  atau (sebelum(ini.status), ini.status) dalam
       [(draf, diajukan), (diajukan, disetujui), (diajukan, ditolak),
        (disetujui, diposting)]
```
- Draf → diajukan: **diterima**.
- Draf → diposting: **ditolak**.
- Diposting → draf: **ditolak**, karena tidak ada di daftar, sehingga dokumen
  yang sudah diposting terkunci.

### K. Loyalitas

#### R1. Poin yang kedaluwarsa, dipakai dari yang tertua · tingkat 2

**Fakta.** Dapat 100 poin (15 Jan 2026, kedaluwarsa 15 Jan 2027); dapat 50 poin
(10 Mar 2026, kedaluwarsa 10 Mar 2027); pakai 120 poin (5 Jun 2026).

**Aturan.** `lipat` seperti FIFO di P2, ditambah dua hal:
- sebelum setiap pemakaian, lapisan yang sudah kedaluwarsa pada tanggal itu
  dibuang;
- saldo pada T menjumlahkan lapisan yang belum kedaluwarsa pada T.

**Hasil yang diharapkan.** Pemakaian 120 = 100 dari Januari + 20 dari Maret.
Saldo per 1 Feb 2027: **30**. Per 1 Apr 2027: **0**.

### L. Logistik

#### X1. Ongkos kirim dengan berat volumetrik · tingkat 1

```
hitungan Paket.ongkir : angka (uang, bertambah):
  misalkan volumetrik = ini.panjang × ini.lebar × ini.tinggi ÷ 5.000 cm³/kg
  bulatkan(terbesar(ini.berat, volumetrik), ke: 0,5 kg, cara: ke_atas)
  × ini.layanan.tarif_per_kg
```
Berat 2,3 kg, ukuran 40 × 30 × 20 cm. Volumetrik 24.000 cm³ ÷ 5.000 = 4,8 kg →
dibulatkan ke atas menjadi 5,0 kg → 5 × 9.000 = **45.000**.

**Catatan.** cm × cm × cm ÷ (cm³/kg) = kg. Satuan ikut dihitung. Lihat temuan T9.

### M. Di luar aturan hitung (penetapan dan perkiraan)

Kasus-kasus ini **sengaja** tidak dihitung, sesuai
[`keputusan/0025`](../keputusan/0025-tiga-golongan-angka.md). Yang diuji adalah
bahwa hasilnya tetap bisa dicatat.

| Kasus | Golongan | Cara mencatat |
|---|---|---|
| B1. Ramalan penjualan bulan depan | perkiraan | Fakta `Ramalan.jumlah`, pelaku "model ramalan v2", tingkat keyakinan 0,7 |
| B2. Nomor faktur berurutan | penetapan | Fakta `Faktur.nomor`, ditetapkan saat faktur dicatat |
| B3. Pelanggan memilih membayar faktur F-12 | penetapan | Fakta `Pembayaran.faktur = F-12` |
| B4. Jadwal jaga perawat terbaik | perkiraan | Fakta-fakta jadwal, pelaku "penjadwal otomatis", penyetuju kepala perawat |

Semuanya bisa dicatat dengan bentuk fakta yang ada.

---

## 5. Ringkasan hasil

| | Banyaknya |
|---|---|
| Kasus | 38 |
| Domain | 12 |
| Bisa ditulis dengan tingkat 1 | 26 |
| Butuh tingkat 2 (urut dan lipat) | 5: P2, P3, J3, C1, R1 |
| Butuh tingkat 3 (rekursi terbatas) | 3: M1, M2, O1 |
| Di luar hitungan, tetapi bisa dicatat | 4: B1–B4 |
| **Tidak bisa ditulis** | **0** |

Semua kasus bisa ditulis, **tetapi 17 di antaranya hanya setelah operasi
bertanda ★ ditambahkan**. Tanpa tambahan itu, daftar di keputusan 0026 belum
cukup. Empat kasus lain (S4, G1, L2, X1) memakai `misalkan` hanya supaya lebih
mudah dibaca.

Ke-12 mesin hitung yang dicatat di percobaan PoC semuanya tertangani:

| Mesin di PoC | Kasus |
|---|---|
| jumlah, cacah, min, maks | K1, C2 |
| parameter | G2 |
| rumus | S1, E1 |
| konversi | K2, X1 |
| alokasi | K5 |
| jadwal | K4, K6 |
| pencocokan | P1, J3, B3 |
| dua sisi | K3 |
| siklus status | O3 |
| syarat | P4, S3 |
| izin | O2 |
| hitungan di atas hitungan | K4, P2, J2 |

---

## 6. Temuan untuk `06-aturan-hitung`

| No | Temuan | Ditemukan di |
|---|---|---|
| T1 | **Rentang setengah terbuka**: dari mulai sampai **sebelum** selesai. Tanpa ini, sewa 10–13 dan 13–15 dianggap bentrok, dan hari bisa terhitung dua kali | S2, S3 |
| T2 | **`pada` dan `riwayat`**: membaca nilai pada waktu lain, dan nilai-nilai yang berlaku sepanjang sebuah rentang. Ini operasi khas fakta dua waktu, dan berlaku juga untuk sifat hitungan | K2, S2, G2, G3, J2 |
| T3 | **`kelompokkan`**: menjumlah per kelompok. Laporan per kategori pun membutuhkannya | M1 |
| T4 | **`semua_benar` dan `ada_yang`** | P4, O2 |
| T5 | **`misalkan`, rekaman, dan kumpulan** sebagai keadaan untuk `lipat` | P2, R1, S4 |
| T6 | **Nilai antara**: kumpulan, rentang, dan rekaman boleh dipakai di dalam hitungan dan di hitungan `bantu`. Hasil sifat hitungan tetap salah satu dari tujuh jenis nilai | K4, K5, M1 |
| T7 | **`bagi_habis`** dengan cara sisa yang dinyatakan | K4, K5, K6 |
| T8 | **Pecahan pasti.** Angka desimal tidak bisa menulis 1 ÷ 3. Perhitungan antara memakai pecahan pasti, dan hasil akhir **wajib dibulatkan** bila tidak bisa ditulis sebagai desimal berujung. `pangkat` dengan pangkat pecahan wajib menyatakan ketelitian | P3, G3, J2 |
| T9 | **Aljabar satuan.** Tambah dan kurang hanya untuk satuan yang sama; kali dan bagi menggabungkan satuan; perbandingan hanya untuk besaran yang sama | X1 |
| T10 | **Letak pembulatan adalah isi** dan harus tertulis: per baris atau di akhir bisa memberi hasil berbeda | G3, K4 |
| T11 | **Syarat untuk masa depan** diperiksa untuk setiap waktu dalam rentangnya | P4 |
| T12 | **`T` boleh disebut** di dalam aturan, sebagai waktu yang ditanyakan, bukan "sekarang" | P1, K4 |
| T13 | **Pemeriksaan arah** oleh mesin | K1 |
| T14 | **Kebijakan tetap adalah turunan; pilihan per kejadian adalah penetapan** | J3, B3 |
| T15 | **Tanggal kejadian.** Fakta tentang kejadian berlaku sejak kejadiannya, sehingga pembacaan pada T sudah membuang kejadian yang belum terjadi. Sifat `tanggal` tetap dipakai untuk saringan periode. Perlu pedoman di kamus | K1, K2 |
| T16 | **Tidak dapat dihitung menular**: satu bagian yang tidak dapat dihitung membuat seluruh hasil tidak dapat dihitung, beserta alasannya, kecuali dijaga dengan `jika ada(…)` | K2, P2 |
| T17 | **Satu kejadian yang dicatat di dua modul** tetap terhitung dua kali. Ini masalah data, tidak bisa dicegah bentuk | P1 |
| T18 | **`tiap`, `gabung`, dan `tidak_dapat_dihitung`** dipakai di M1 dan P2 tetapi belum tercantum di daftar operasi. Ditemukan saat menulis `06-aturan-hitung`, dan kini tercantum. `kelompokkan` disederhanakan menjadi kelompok berisi kunci dan anggota, dan hasil M1 yang berupa kumpulan dipindah ke `bantu` | M1, P2 |

---

## 7. Langkah berikutnya

1. **Pemeriksaan angka independen.** Putaran 1 selesai oleh agen AI yang
   terpisah ([`periksa/01-hitung.md`](periksa/01-hitung.md)). Pemeriksaan
   oleh akuntan manusia masih dianjurkan.
2. **Penghitung acuan.** Program kecil yang menjalankan semua kasus persis
   menurut `06-aturan-hitung`. Selesai untuk ke-38 kasus
   ([`acuan/`](acuan/README.md)). K4, K5, K6, dan C2 kini tingkat 2, karena
   memakai pustaka hitung yang ditulis dengan `lipat`.
3. **Uji skala.** Jutaan fakta buatan; hitung penuh, pembaruan bertahap, dan
   koreksi mundur.
4. **Implementasi kedua**, misalnya terjemahan ke SQL. Hasilnya harus sama
   persis dengan penghitung acuan.

Langkah 2 sampai 4 dikerjakan setelah draf `06-aturan-hitung` ada, dan sebelum
dokumen itu dibekukan. Langkah 3 dan 4 dikerjakan di sistem pertama yang
dibangun dari standar, dengan uji kesesuaian sebagai ukurannya
([`keputusan/0052`](../keputusan/0052-uji-singkat-lalu-dikunci.md)).
