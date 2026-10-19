# 0020. Sifat wajib diperiksa per aksi

Tanggal: 2026-10-17
Status: diterima

**Latar**
Setiap sifat menyatakan banyaknya nilai, dan sebagian sifat wajib untuk sebuah
konsep. Fakta dicatat satu per satu, sehingga "wajib" tidak bisa diperiksa
pada setiap fakta sendiri-sendiri.

**Keputusan**
- Setiap sifat menyatakan **banyaknya nilai**: satu atau banyak.
- Kewajiban diperiksa **per aksi**: setelah semua fakta dalam satu aksi
  diperhitungkan, setiap hal yang disentuh aksi itu wajib punya nilai untuk
  setiap sifat yang wajib bagi jenisnya.
- Pada saat yang sama diperiksa juga bahwa setiap sifat berlaku untuk jenis
  subjeknya, dan setiap rujukan menunjuk hal dengan konsep yang benar.
- Aksi yang gagal ditolak seluruhnya.

**Alternatif**
- *Wajib diperiksa per fakta.* Ditolak: fakta pertama tentang sebuah hal
  selalu gagal, karena fakta lainnya belum dicatat.
- *Wajib hanya sebagai peringatan.* Ditolak: data yang tidak lengkap masuk
  diam-diam, dan "wajib" kehilangan artinya.
- *Memeriksa semua hal setelah setiap aksi.* Ditolak: satu hal lama yang belum
  lengkap, misalnya setelah sebuah sifat baru dijadikan wajib, akan menghentikan
  semua pencatatan lain.

**Akibat**
- Menjadikan sebuah sifat wajib tidak mengubah arti, tetapi wajib dilaporkan
  tersendiri oleh mesin yang menghitung jenis perubahan.
