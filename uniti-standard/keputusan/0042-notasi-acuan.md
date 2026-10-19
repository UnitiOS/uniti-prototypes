# 0042. Notasi acuan: satu cara menulis aturan, contoh, dan kartu

Tanggal: 2026-10-19
Status: diterima

**Latar**
`06-aturan-hitung` dan `08-bukti` memakai notasi acuan, tetapi belum merinci
urutan operator, cara menulis angka dan satuan, cara menulis nama lengkap,
dan cara menulis contoh untuk mesin. Penghitung acuan tidak bisa dibuat tanpa
rincian itu, dan dua implementasi bisa membaca tulisan yang sama dengan cara
berbeda.

**Keputusan**
- Notasi acuan dirinci di `lampiran/A-tata-tulis.md`. Yang distandarkan tetap
  arti di dokumen bentuk; format lain boleh dipakai bila artinya sama persis.
- Lambang hitung ditulis dengan lambang matematika (`×`, `÷`, `−`, `≤`).
  Tanda hubung dan garis miring hanya dipakai di nama, alamat, dan satuan.
- Angka memakai koma desimal dan titik ribuan. Tanggal memakai nama bulan
  Indonesia dan selalu menyebut tahun.
- Urutan baca operator ditetapkan dalam satu tabel. Perbandingan tidak
  berantai, dan `jika` selalu memakai `selain itu`.
- Setiap operasi punya bentuk panggilan yang tetap, sehingga argumen bernama
  dan pengikat bisa dibedakan tanpa tanda tambahan.
- Kartu dan aturan punya bentuk lengkap untuk modul yang dibekukan, dan bentuk
  ringkas untuk kutipan.
- Contoh ditulis satu fakta per baris, dengan label untuk fakta yang menjadi
  sasaran.
- Di berkas Markdown, tulisan untuk mesin ada di blok kode bertanda `uniti`.

**Alternatif**
- *Lambang ASCII (`*`, `-`, `/`).* Ditolak untuk sekarang: `-` dan `/` sudah
  dipakai di nama modul dan alamat. Padanan ASCII untuk lambang lain menjadi
  pertanyaan terbuka.
- *YAML atau JSON sebagai notasi acuan.* Ditolak: sulit dibaca pemilik usaha
  di contoh. Format mesin boleh ditambahkan sebagai lampiran lain.
- *Tanggal ISO 8601 di notasi acuan.* Ditolak untuk notasi acuan karena
  kurang mudah dibaca; tetap menjadi padanan untuk format mesin.

**Akibat**
- Penghitung acuan membaca notasi ini apa adanya.
- Contoh di `08-bukti` §4 ditulis ulang dengan tahun dan zona waktu.
- Tujuh celah arti di `06` dan `08` ditemukan, dan ditetapkan di
  [`0043`](0043-pelengkap-dari-tata-tulis.md).
