# 0023. Daftar hubungan yang tertutup

Tanggal: 2026-10-17
Status: diterima

**Latar**
Isi saling menunjuk: turunan ke induk, sifat ke konsep, pilihan ke daftar, isi
ke standar luar. Bila jenis hubungan bisa dibuat sendiri, mesin tidak bisa
memahami isi buatan orang lain.

**Keputusan**
- Daftar hubungan adalah bentuk, dan tertutup. Dua golongan:
  - **susunan**: jenis dari, berlaku untuk, merujuk ke, memakai daftar, masuk
    daftar;
  - **makna**: diganti oleh, dan empat jembatan (sama persis, lebih luas, lebih
    sempit, mirip).
- Setiap hubungan hanya berlaku bagi organisasi yang memasang modul tempat ia
  ditulis.
- Tidak ada hubungan yang mengubah isi yang ditunjuknya.
- **Kebalikan dari** dan **bagian dari** sengaja belum disediakan, dan boleh
  ditambahkan kelak tanpa merusak.

**Alternatif**
- *Hubungan bebas buatan isi.* Ditolak: setara dengan menambah bentuk lewat
  isi, sehingga mesin tidak bisa lagi memeriksanya.
- *Menyediakan kebalikan dan bagian dari sejak awal.* Ditolak untuk sekarang:
  belum terbukti perlu, dan bentuk dibuat sekecil mungkin.

**Akibat**
- "Masuk daftar", "merujuk ke", dan "memakai daftar" tercantum di daftar ini
  sebagai akibat keputusan 0016 dan 0017.
