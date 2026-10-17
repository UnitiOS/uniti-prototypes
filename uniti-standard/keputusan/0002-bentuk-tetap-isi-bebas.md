# 0002. Bentuk tetap, isi bebas; tiga lapis

Tanggal: 2026-10-17
Status: diterima

**Latar**
Uniti ingin bisa diikuti komunitas open source, perusahaan, dan domain apa
pun, dan ingin standarnya tidak perlu berubah ketika kebutuhan bertambah.
Pengalaman prototipe menunjukkan dua hal:
- bagian yang hanya berupa bentuk (cara mencatat fakta) tetap stabil selama
  isi di atasnya berganti berkali-kali;
- konsep isi yang dimasukkan ke lapis dasar (misalnya "aliran" dan
  "kejadian") justru tidak terpakai dan harus dibongkar.

Standar lain yang bertahan lama memakai pola yang sama: kontainer pengiriman,
alamat web, dan Unicode menstandarkan bentuknya, sementara isinya tumbuh tanpa
batas.

**Keputusan**
- Yang distandarkan secara ketat adalah **bentuk**. **Isi** bebas, selama
  ditulis dalam bentuk.
- Ada tiga lapis:
  - **Bentuk** (tata bahasa): tidak memuat satu konsep domain pun;
  - **Kamus** (kata-kata bersama): isi yang dibutuhkan banyak organisasi;
  - **Modul** (cerita): isi satu bidang atau satu organisasi.
- Lapis dasar yang sebelumnya disebut "core" sekarang berarti **bentuk
  saja**. Ia tidak lagi berisi konsep.
- Bentuk hanya boleh bertambah, sangat jarang, dan tidak pernah mengubah atau
  menghapus yang sudah ada.

**Alternatif**
- *Core berisi bentuk ditambah sedikit konsep universal* (misalnya "hal",
  "kejadian", "sumber daya"). Ditolak: konsep yang tampak universal ternyata
  ditafsirkan berbeda oleh setiap pembuat, dan sekali masuk ke lapis dasar
  tidak bisa diganti siapa pun.
- *Standar lengkap untuk semua kebutuhan sejak awal.* Ditolak: cakupannya
  terlalu luas, dan setiap tebakan yang salah menjadi permanen.

**Akibat**
- Konsep yang tadinya di core pindah ke kamus, atau dibuang bila tidak
  dibutuhkan.
- Bentuk diuji dengan beberapa domain di luar enterprise sebelum dinyatakan
  stabil (`00-prinsip` P12).
- Kamus dimulai kecil dan tumbuh lewat aturan masuk kamus.
