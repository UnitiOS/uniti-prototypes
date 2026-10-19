# 0017. Sifat berdiri sendiri, dan boleh ditambahkan ke konsep milik orang lain

Tanggal: 2026-10-17
Status: diterima

**Latar**
Isi dari pembuat yang berbeda harus bisa digabung. Bila setiap sifat menjadi
milik satu konsep, "nama" di sepuluh konsep menjadi sepuluh sifat yang
berbeda. Bila konsep milik orang lain tidak bisa diperluas, setiap kebutuhan
kecil memaksa orang menyalin atau membuat konsep baru.

**Keputusan**
- Sifat punya **alamat sendiri** dan boleh dipakai oleh banyak konsep.
- Sebuah sifat **berlaku untuk** sebuah konsep lewat pernyataan, yang boleh
  ditulis oleh siapa pun di modulnya sendiri, dan hanya berlaku bagi
  organisasi yang memasang modul itu.
- Pernyataan itu menyebut apakah sifatnya **wajib**. Hanya pemilik konsep yang
  boleh menjadikan sebuah sifat wajib untuk konsepnya.

**Alternatif**
- *Sifat milik konsep, seperti kolom tabel.* Ditolak: arti yang sama tercecer
  di banyak alamat, dan isi sulit digabung.
- *Tidak boleh menambah ke konsep milik orang lain.* Ditolak: setiap tambahan
  kecil harus menunggu pemilik atau membuat turunan.
- *Tambahan pihak lain boleh wajib.* Ditolak: modul lain yang mencatat konsep
  itu tidak tahu sifat tambahannya, sehingga aksinya akan ditolak tanpa
  sebab yang ia kenal.

**Akibat**
- Wajib melekat pada pasangan sifat dan konsep, bukan pada sifat saja.
- Pihak lain yang butuh sifat wajib membuat konsep turunan miliknya sendiri.
