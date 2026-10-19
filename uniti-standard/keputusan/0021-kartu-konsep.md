# 0021. Kartu konsep dan kartu sifat

Tanggal: 2026-10-17
Status: diterima

**Latar**
Konsep dibaca oleh manusia dan mesin dari banyak organisasi. Arti yang hanya
ada di kepala pembuatnya tidak bisa dipakai bersama.

**Keputusan**
- Setiap konsep punya **kartu konsep**. Wajib: alamat, label minimal satu
  bahasa, arti, minimal satu **yang termasuk**, dan minimal satu **yang tidak
  termasuk**. Boleh: induk, sifat, jembatan, catatan.
- Untuk konsep di kamus, yang termasuk dan yang tidak termasuk diambil dari
  minimal dua domain yang berbeda.
- Setiap sifat punya **kartu sifat**. Wajib: alamat, label, arti, jenis nilai,
  banyaknya nilai, tanda data pribadi, dan, sesuai jenis nilainya, konsep yang
  dirujuk atau daftar pilihannya.
- Disebut "yang termasuk" dan "yang tidak termasuk", bukan "contoh", supaya
  tidak tertukar dengan contoh sebagai bukti (`bentuk/08-bukti.md`).

**Alternatif**
- *Hanya arti, tanpa yang termasuk dan yang tidak termasuk.* Ditolak: arti
  sebuah konsep paling sering keliru di batas-batasnya, dan batas paling jelas
  ditunjukkan dengan contoh nyata.
- *Syarat yang sama ketatnya untuk modul dan kamus.* Ditolak: modul milik satu
  organisasi tidak selalu punya contoh dari domain lain.

**Akibat**
- Templat kartu konsep dan kartu sifat dimuat di `isi/` (tahap 6).
