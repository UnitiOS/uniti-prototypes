# 0026. Operasi hitung tertutup, bertingkat, dan selalu selesai

Tanggal: 2026-10-19
Status: sebagian diganti oleh 0045. Daftar operasi menjadi inti hitung, dan
cara hitung yang memuat pilihan cara ditulis di pustaka hitung, bukan
ditambahkan lewat versi standar.

**Latar**
Aturan hitung harus bisa ditulis oleh siapa pun, dibaca mesin, diperiksa,
dibandingkan antarversi, dan dijalankan oleh implementasi yang berbeda dengan
hasil yang sama. Bahasa yang terlalu bebas kehilangan semua sifat itu; bahasa
yang terlalu sempit tidak bisa menampung kenyataan.

**Keputusan**
- Aturan hitung ditulis dengan **daftar operasi tertutup** yang ditetapkan
  standar, bukan dengan bahasa pemrograman bebas.
- Daftar operasi disusun dari **balok**, bukan dari pola bisnis: ambil,
  kumpulkan, ringkas, hitung, waktu, pilih, satuan, urut dan lipat, rekursi
  terbatas.
- Operasinya **bertingkat**:
  - **tingkat 1**: semua operasi kecuali urut-lipat dan rekursi;
  - **tingkat 2**: ditambah urut dan lipat;
  - **tingkat 3**: ditambah rekursi terbatas.
  Implementasi menyatakan tingkat yang didukungnya dan diuji sesuai tingkat
  itu.
- Setiap aturan **pasti selesai**. Rekursi yang berputar menghasilkan "tidak
  dapat dihitung", bukan macet.
- Hasil **sama di implementasi mana pun**: angka pasti, pembulatan yang
  dinyatakan, urutan yang pasti beserta pemecah serinya, dan tanpa "sekarang"
  yang diam-diam.
- Operasi baru ditambahkan lewat versi standar, berdasarkan kasus nyata yang
  sudah diuji.
- Sebelum `06-aturan-hitung` dibekukan, daftar operasi diuji dengan kasus sulit
  dari banyak domain ([`uji/01-hitung.md`](../uji/01-hitung.md)), lalu dengan
  penghitung acuan, uji skala, dan implementasi kedua.

**Alternatif**
- *Kode program bebas.* Ditolak: tidak bisa diperiksa, tidak bisa
  dibandingkan antarversi, dan hanya berjalan di satu sistem.
- *Memakai bahasa rumus yang sudah ada* (FEEL, SQL, CEL). Ditolak sebagai
  dasar, karena setiap bahasa itu membawa banyak hal di luar kebutuhan dan
  tidak dirancang untuk membaca fakta pada dua waktu. Boleh dijembatani di
  lampiran.
- *Satu tingkat saja.* Ditolak: memaksa setiap implementasi mendukung operasi
  paling sulit sejak awal.

**Akibat**
- Uji kertas menjadi syarat penulisan `06-aturan-hitung` dan `08-bukti`.
- Tingkat kesesuaian menjadi dasar teknis uji kesesuaian
  ([`kajian/01-ekosistem.md`](../kajian/01-ekosistem.md), B7).
