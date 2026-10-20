# Loyalitas

Kasus R1 dari uji kertas ([`uji/01-hitung.md`](../../01-hitung.md) §4.K),
ditulis dalam notasi acuan.

## R1. Poin yang kedaluwarsa, dipakai dari yang tertua

Uji kertas hanya menceritakan aturannya: `lipat` seperti FIFO di P2, ditambah
dua hal. Di sini ditulis utuh. Lapisan yang sudah kedaluwarsa dibuang dengan
`lipat` juga, karena inti tidak punya saringan atas kumpulan antara
(06 §8 pertanyaan 3). Poin tidak berlaku lagi mulai tanggal kedaluwarsanya.

```uniti
modul kertas/r1@v1

konsep Anggota
konsep MutasiPoin

daftar MacamMutasi, tertutup
  pilihan:
    dapat
    pakai

sifat anggota : rujukan Anggota
sifat tanggal : tanggal
sifat macam : pilihan MacamMutasi
sifat jumlah : angka (posisi)
sifat kedaluwarsa : tanggal

berlaku untuk MutasiPoin:
  anggota      wajib
  tanggal      wajib
  macam        wajib
  jumlah       wajib
  kedaluwarsa

bantu Anggota.lapisan_poin : kumpulan:
  lipat(semua(MutasiPoin, m: m.anggota = ini),
        urut: m: m.tanggal,
        awal: [],
        langkah: (k, m):
          jika m.macam = dapat
          maka tambah_akhir(k, {jumlah: m.jumlah, kedaluwarsa: m.kedaluwarsa})
          selain itu pakai_poin(masih_berlaku(k, m.tanggal), m.jumlah))

bantu masih_berlaku(lapisan, t) : kumpulan:
  lipat(lapisan, awal: [],
        langkah: (s, l): jika l.kedaluwarsa > t maka tambah_akhir(s, l) selain itu s)

bantu pakai_poin(lapisan, n) : kumpulan:
  misalkan h = lipat(lapisan,
                     awal: {perlu: n, lapisan: []},
                     langkah: (a, l):
                       misalkan ambil = terkecil(l.jumlah, a.perlu)
                       {perlu: a.perlu − ambil,
                        lapisan: jika l.jumlah > ambil
                                 maka tambah_akhir(a.lapisan, l dengan jumlah = l.jumlah − ambil)
                                 selain itu a.lapisan})
  jika h.perlu > 0 maka tidak_dapat_dihitung("poin tidak cukup")
  selain itu h.lapisan

hitungan Anggota.saldo_poin : angka (posisi), tertutup:
  jumlah(ini.lapisan_poin, l: jika l.kedaluwarsa > T maka l.jumlah selain itu 0)

contoh saldo_februari_2027
  macam        hitung
  nama         Saldo sesudah poin Januari kedaluwarsa
  penjelasan   Pemakaian 120 diambil 100 dari Januari dan 20 dari Maret.
               Tersisa 30 dari Maret, yang berlaku sampai sebelum 10 Maret
               2027. Bila diambil dari yang termuda lebih dulu, saldo ini 0.
  zona         WIB
  fakta        dicatat 5 Jun 2026 12.00
    ani   jenis        Anggota       berlaku 1 Jan 2026
    m1    jenis        MutasiPoin    berlaku 15 Jan 2026
    m1    anggota      ani           berlaku 15 Jan 2026
    m1    tanggal      15 Jan 2026   berlaku 15 Jan 2026
    m1    macam        dapat         berlaku 15 Jan 2026
    m1    jumlah       100           berlaku 15 Jan 2026
    m1    kedaluwarsa  15 Jan 2027   berlaku 15 Jan 2026
    m2    jenis        MutasiPoin    berlaku 10 Mar 2026
    m2    anggota      ani           berlaku 10 Mar 2026
    m2    tanggal      10 Mar 2026   berlaku 10 Mar 2026
    m2    macam        dapat         berlaku 10 Mar 2026
    m2    jumlah       50            berlaku 10 Mar 2026
    m2    kedaluwarsa  10 Mar 2027   berlaku 10 Mar 2026
    m3    jenis        MutasiPoin    berlaku 5 Jun 2026
    m3    anggota      ani           berlaku 5 Jun 2026
    m3    tanggal      5 Jun 2026    berlaku 5 Jun 2026
    m3    macam        pakai         berlaku 5 Jun 2026
    m3    jumlah       120           berlaku 5 Jun 2026
  tanya        ani.saldo_poin   T: 1 Feb 2027   D: 1 Feb 2027
  hasil        30

contoh saldo_april_2027
  macam        hitung
  nama         Saldo sesudah semua poin kedaluwarsa
  penjelasan   Poin Maret kedaluwarsa 10 Maret 2027, jadi per 1 April 2027
               saldonya 0.
  zona         WIB
  fakta        sama dengan saldo_februari_2027
  tanya        ani.saldo_poin   T: 1 Apr 2027   D: 1 Apr 2027
  hasil        0

contoh saldo_sehari_sebelum_kedaluwarsa
  macam        hitung
  nama         Titik batas: sehari sebelum kedaluwarsa
  penjelasan   Pada 9 Maret 2027 poin Maret masih berlaku: 30.
  zona         WIB
  fakta        sama dengan saldo_februari_2027
  tanya        ani.saldo_poin   T: 9 Mar 2027   D: 9 Mar 2027
  hasil        30

contoh saldo_hari_kedaluwarsa
  macam        hitung
  nama         Titik batas: tepat pada tanggal kedaluwarsa
  penjelasan   Poin tidak berlaku lagi mulai tanggal kedaluwarsanya, jadi
               pada 10 Maret 2027 saldonya 0.
  zona         WIB
  fakta        sama dengan saldo_februari_2027
  tanya        ani.saldo_poin   T: 10 Mar 2027   D: 10 Mar 2027
  hasil        0
```
