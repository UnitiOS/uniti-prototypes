# 0004. Lokasi, bahasa, dan cara meninjau standar

Tanggal: 2026-10-17
Status: sebagian diganti oleh 0048 dan 0052. Kepemilikan pindah dari tahap 4
ke v0.2 (0048). Tahap 7 menjadi uji singkat, dan tahap 8 ditambahkan (0052).

**Latar**
Standar perlu tempat, bahasa, dan cara kerja sebelum isinya ditulis.

**Keputusan**
- **Lokasi:** direktori `uniti-standard/` di root repositori. Namanya sengaja
  berbeda dari kode yang sudah ada supaya tidak tertukar. Kelak direktori ini
  boleh dipindah ke repositori sendiri, karena standar berdiri terpisah dari
  implementasinya.
- **Bahasa:** bahasa Indonesia selama standar dibentuk, lalu diterjemahkan ke
  bahasa Inggris saat stabil. Padanan bahasa Inggris setiap istilah dicatat
  sejak awal.
- **Cara kerja:** ditulis bertahap. Setiap tahap ditulis sebagai draf,
  ditinjau pemilik, keputusannya dicatat di sini, lalu di-commit atas
  persetujuan pemilik.

| Tahap | Isi |
|---|---|
| 1 | Kerangka, prinsip, istilah, susunan dokumen |
| 2 | Fakta, alamat, perubahan |
| 3 | Nilai, konsep, hubungan |
| 4 | Aturan hitung, bukti, kepemilikan |
| 5 | Uji bentuk lintas domain |
| 6 | Isi awal: kartu konsep, daftar kode, kamus pertama |
| 7 | Uji singkat: masuk akal, dan lebih baik dari prototipe (0052) |
| 8 | Mengunci v0.1, menerjemahkannya ke bahasa Inggris, dan mengemasnya (0052) |

**Alternatif**
- *Langsung bahasa Inggris.* Ditolak untuk sekarang: lebih sulit ditinjau
  selama isinya masih dibentuk.
- *Nama direktori `standard/`.* Ditolak: mudah tertukar dengan bagian kode
  yang bernama sama.

**Akibat**
- Nama berkas dan judul memakai bahasa Indonesia sampai terjemahan dibuat.
