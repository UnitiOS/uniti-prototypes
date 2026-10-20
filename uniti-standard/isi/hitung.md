# Pustaka hitung

Status: draf

Pustaka hitung yang pertama: bantu tanpa konsep di modul kamus
`uniti/hitung`, ditulis hanya dengan inti hitung
([`06-aturan-hitung`](../bentuk/06-aturan-hitung.md) §2.5;
[`keputusan/0045`](../keputusan/0045-inti-dan-pustaka-hitung.md)).

Isinya arti `rata`, `median`, `persentil`, `bulatkan`, `bagi_habis`, dan
pengubahan mata uang yang dulu menjadi operasi. Asalnya percobaan di
[`uji/acuan/percobaan/`](../uji/acuan/percobaan/README.md). Contohnya
dijalankan penghitung acuan bersama kasus, dan ujinya ada di
[`uji/acuan/operasi/uji_pustaka.py`](../uji/acuan/operasi/uji_pustaka.py).

## Pustaka

```uniti
modul uniti/hitung@v0

daftar CaraBulat, tertutup
  label.id     Cara membulatkan
  arti.id      Ke mana angka dibulatkan bila tidak tepat di kelipatannya.
  pilihan:
    biasa
    ke_atas
    ke_bawah

daftar CaraSisa, tertutup
  label.id     Penerima sisa bagi habis
  arti.id      Bagian mana yang menerima sisa pembulatan, supaya jumlah
               bagian tepat sama dengan totalnya.
  pilihan:
    pecahan_terbesar
    ke_awal
    ke_akhir

bantu rata(k) : angka
  arti.id      Rata-rata. Kumpulan kosong tidak dapat dihitung.
  aturan:
    jika banyaknya(k) = 0 maka tidak_dapat_dihitung("rata atas kumpulan kosong")
    selain itu jumlah(k) ÷ banyaknya(k)

bantu diurutkan(k) : kumpulan
  arti.id      Kumpulan yang sama, diurutkan dari yang terkecil.
  aturan:
    lipat(k, urut: x: x, awal: [], langkah: (s, x): tambah_akhir(s, x))

bantu anggota_ke(k, i) : angka
  arti.id      Anggota ke-i, mulai dari 1, dari kumpulan berurutan.
  aturan:
    lipat(k, awal: {n: 0, hasil: 0},
          langkah: (s, x): {n: s.n + 1, hasil: jika s.n + 1 = i maka x selain itu s.hasil}
    ).hasil

bantu median(k) : angka
  arti.id      Nilai tengah. Bila banyaknya genap, rata-rata dua nilai
               tengah. Kumpulan kosong tidak dapat dihitung.
  aturan:
    misalkan n = banyaknya(k)
    misalkan u = diurutkan(k)
    jika n = 0 maka tidak_dapat_dihitung("median atas kumpulan kosong")
    selain itu jika kelipatan_bawah(n ÷ 2, ke: 1) × 2 = n
      maka (anggota_ke(u, n ÷ 2) + anggota_ke(u, n ÷ 2 + 1)) ÷ 2
    selain itu anggota_ke(u, (n + 1) ÷ 2)

bantu persentil(k, p) : angka
  arti.id      Peringkat terdekat: anggota ke-⌈p × banyaknya⌉.
  aturan:
    misalkan n = banyaknya(k)
    jika bukan (p > 0 dan p ≤ 1) maka tidak_dapat_dihitung("p di luar 0 < p ≤ 1")
    selain itu jika n = 0 maka tidak_dapat_dihitung("persentil atas kumpulan kosong")
    selain itu anggota_ke(diurutkan(k), − kelipatan_bawah(− (p × n), ke: 1))

bantu bulatkan(n, ke, cara) : angka
  arti.id      Membulatkan n ke kelipatan ke. Cara biasa: setengah
               menjauhi nol. Cara ke_atas dan ke_bawah: ke bilangan yang
               lebih besar dan yang lebih kecil, juga untuk angka negatif.
  aturan:
    jika cara = ke_bawah maka kelipatan_bawah(n, ke: ke)
    selain itu jika cara = ke_atas maka − kelipatan_bawah(− n, ke: ke)
    selain itu jika n ≥ 0 maka kelipatan_bawah(n + ke ÷ 2, ke: ke)
    selain itu − kelipatan_bawah(− n + ke ÷ 2, ke: ke)

bantu ubah_uang(n, ke, kurs) : angka
  arti.id      Mengubah n ke mata uang ke. Kurs bersatuan mata uang
               tujuan per mata uang asal, dan hanya dibaca bila mata
               uangnya berbeda.
  aturan:
    jika satuan(n) = ke maka n
    selain itu jika satuan(n × kurs) = ke maka n × kurs
    selain itu tidak_dapat_dihitung("kurs tidak sesuai dengan mata uangnya")

bantu menurut_anggota(daftar) : kumpulan
  arti.id      Rekaman-rekaman {anggota, …}, diurutkan menurut pemecah
               seri anggotanya.
  aturan:
    lipat(daftar, urut: d: d.anggota, awal: [], langkah: (s, d): tambah_akhir(s, d))

bantu bagi_habis(total, daftar, ke, sisa) : kumpulan
  arti.id      Membagi total menurut bobot, dengan jumlah bagian tepat
               sama dengan total. daftar: kumpulan berurutan berisi
               rekaman {anggota, bobot}. Hasil: kumpulan berurutan berisi
               rekaman {anggota, bagian}, menurut urutan daftar.
  aturan:
    misalkan urut = lipat(daftar, awal: [],
                          langkah: (s, d): tambah_akhir(s, {anggota: d.anggota, bobot: d.bobot,
                                                            i: banyaknya(s) + 1}))
    misalkan jb = jumlah(urut, d: d.bobot)
    misalkan tanda = jika total < 0 maka −1 selain itu 1
    misalkan n = tanda × total ÷ ke
    misalkan bagian = tiap(urut, d: {anggota: d.anggota, i: d.i,
                                     tepat: d.bobot × n ÷ jb,
                                     dasar: kelipatan_bawah(d.bobot × n ÷ jb, ke: 1)})
    misalkan lebih = n − jumlah(bagian, b: b.dasar)
    misalkan banyak = banyaknya(urut)
    jika ada_yang(urut, d: d.bobot < 0) maka tidak_dapat_dihitung("ada bobot negatif")
    selain itu jika jb = 0 maka tidak_dapat_dihitung("jumlah bobot nol")
    selain itu jika kelipatan_bawah(n, ke: 1) ≠ n
      maka tidak_dapat_dihitung("total bukan kelipatan ke")
    selain itu tiap(bagian, b:
      misalkan pecahan = b.tepat − b.dasar
      misalkan tambahan = (jika sisa = ke_awal maka (jika b.i = 1 maka lebih selain itu 0)
        selain itu jika sisa = ke_akhir maka (jika b.i = banyak maka lebih selain itu 0)
        selain itu jika jumlah(bagian, c: jika c.tepat − c.dasar > pecahan
                                    atau (c.tepat − c.dasar = pecahan dan c.i < b.i)
                                    maka 1 selain itu 0) < lebih
          maka 1 selain itu 0)
      {anggota: b.anggota, bagian: tanda × (b.dasar + tambahan) × ke})
```

## Pemakaian dan contoh

Contoh di bawah memakai pustaka dari modul lain, seperti modul domain
nantinya. Bantu tanpa konsep tidak bisa ditanyakan langsung di contoh, jadi
setiap bantu dicontohkan lewat sifat hitungan.

```uniti
modul contoh/pemakai@v1
  pakai uniti/hitung@v0

konsep Kelompok
konsep Data
konsep Ruang
konsep Kurs

sifat kelompok : rujukan Kelompok
sifat nilai : angka (posisi)
sifat luas : angka (panjang², posisi)
sifat harga : angka (uang, posisi)
sifat nilai_tukar : angka (uang/uang, posisi)
sifat sewa : angka (uang, posisi)

berlaku untuk Data:
  kelompok     wajib
  nilai        wajib

berlaku untuk Ruang:
  luas         wajib

berlaku untuk Kurs:
  nilai_tukar  wajib

berlaku untuk Kelompok:
  harga
  sewa

bantu Kelompok.nilai_nilai : kumpulan:
  tiap(semua(Data, d: d.kelompok = ini), d: d.nilai)

hitungan Kelompok.median_nilai : angka (posisi), tertutup:
  median(ini.nilai_nilai)

hitungan Kelompok.p90 : angka (posisi), tertutup:
  persentil(ini.nilai_nilai, 0,9)

hitungan Kelompok.rata_dibulatkan : angka (posisi), tertutup:
  bulatkan(rata(ini.nilai_nilai), 1, biasa)

hitungan Kelompok.harga_idr : angka (uang, posisi), tertutup:
  ubah_uang(ini.harga, IDR, satu(semua(Kurs)).nilai_tukar)

hitungan Ruang.bagian_sewa : angka (uang, posisi), tertutup:
  misalkan g = satu(semua(Kelompok))
  jumlah(bagi_habis(g.sewa, menurut_anggota(tiap(semua(Ruang), r: {anggota: r, bobot: r.luas})),
                    1 IDR, pecahan_terbesar),
         b: jika b.anggota = ini maka b.bagian selain itu 0 IDR)

contoh median_dengan_nilai_sama
  macam        hitung
  nama         Median dengan nilai yang sama
  penjelasan   Nilai 7, 3, 7, dan 5. Diurutkan 3, 5, 7, 7; median (5 + 7) ÷ 2
               = 6. Dua nilai 7 sama, jadi urutannya tidak penting.
  fakta        dicatat 1 Okt 2026
    g    jenis     Kelompok   berlaku 1 Okt 2026
    d1   jenis     Data       berlaku 1 Okt 2026
    d1   kelompok  g          berlaku 1 Okt 2026
    d1   nilai     7          berlaku 1 Okt 2026
    d2   jenis     Data       berlaku 1 Okt 2026
    d2   kelompok  g          berlaku 1 Okt 2026
    d2   nilai     3          berlaku 1 Okt 2026
    d3   jenis     Data       berlaku 1 Okt 2026
    d3   kelompok  g          berlaku 1 Okt 2026
    d3   nilai     7          berlaku 1 Okt 2026
    d4   jenis     Data       berlaku 1 Okt 2026
    d4   kelompok  g          berlaku 1 Okt 2026
    d4   nilai     5          berlaku 1 Okt 2026
  tanya        g.median_nilai   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        6

contoh persentil_90
  macam        hitung
  nama         Persentil 90
  penjelasan   Empat nilai; anggota ke-⌈0,9 × 4⌉ = ke-4 sesudah diurutkan: 7.
  fakta        sama dengan median_dengan_nilai_sama
  tanya        g.p90   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        7

contoh rata_lima_setengah
  macam        hitung
  nama         Rata-rata dibulatkan
  penjelasan   (7 + 3 + 7 + 5) ÷ 4 = 5,5, dibulatkan biasa menjadi 6.
  fakta        sama dengan median_dengan_nilai_sama
  tanya        g.rata_dibulatkan   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        6

contoh median_kosong
  macam        hitung
  nama         Median tanpa data
  penjelasan   Kelompok tanpa data tidak punya median.
  fakta        dicatat 1 Okt 2026
    g    jenis     Kelompok   berlaku 1 Okt 2026
  tanya        g.median_nilai   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        tidak dapat dihitung: dinyatakan aturan

contoh rupiah_tanpa_kurs
  macam        hitung
  nama         Harga rupiah tidak memerlukan kurs
  penjelasan   Harganya sudah dalam rupiah, jadi kurs tidak dicari. Belum
               ada kurs yang dicatat, dan itu tidak membuat hasilnya gagal.
  fakta        dicatat 1 Okt 2026
    g    jenis     Kelompok        berlaku 1 Okt 2026
    g    harga     150.000 IDR     berlaku 1 Okt 2026
  tanya        g.harga_idr   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        150.000 IDR

contoh dolar_dengan_kurs
  macam        hitung
  nama         Harga dolar diubah dengan kurs
  penjelasan   10 USD dengan kurs 16.000 IDR/USD menjadi 160.000 IDR.
  fakta        dicatat 1 Okt 2026
    g    jenis     Kelompok          berlaku 1 Okt 2026
    g    harga     10 USD            berlaku 1 Okt 2026
    k    jenis        Kurs              berlaku 1 Okt 2026
    k    nilai_tukar  16.000 IDR/USD    berlaku 1 Okt 2026
  tanya        g.harga_idr   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        160.000 IDR

contoh sewa_gedung_dibagi_luas
  macam        hitung
  nama         Sewa gedung dibagi menurut luas
  penjelasan   Dari 06 §2.8: 10.000.000 dibagi menurut luas 120, 80, dan
               100 m² menjadi 4.000.000, 2.666.667, dan 3.333.333. Ruang 80 m²
               mendapat sisa 1, karena pecahannya terbesar.
  fakta        dicatat 1 Okt 2026
    g    jenis     Kelompok          berlaku 1 Okt 2026
    g    sewa      10.000.000 IDR    berlaku 1 Okt 2026
    a    jenis     Ruang             berlaku 1 Okt 2026
    a    luas      120 m²            berlaku 1 Okt 2026
    b    jenis     Ruang             berlaku 1 Okt 2026
    b    luas      80 m²             berlaku 1 Okt 2026
    c    jenis     Ruang             berlaku 1 Okt 2026
    c    luas      100 m²            berlaku 1 Okt 2026
  tanya        b.bagian_sewa   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        2.666.667 IDR
```
