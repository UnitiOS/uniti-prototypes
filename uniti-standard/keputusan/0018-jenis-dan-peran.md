# 0018. Jenis dan peran

Tanggal: 2026-10-17
Status: diterima

**Latar**
Budi adalah orang. Ia juga pelanggan Rudi dan karyawan di tempat lain. Bila
setiap peran dijadikan jenis, satu orang bisa tercatat sebagai beberapa hal,
atau jenisnya harus terus diganti setiap kali perannya berubah.

**Keputusan**
- **Jenis** adalah apa sebuah hal itu sebenarnya (Orang, Barang, Sewa), dan
  tidak berubah. Fakta jenis hanya boleh dikoreksi atau ditarik, tidak diganti
  dan tidak diakhiri.
- **Peran** (pelanggan, karyawan, pasien) dicatat sebagai **rujukan dari hal
  lain**, misalnya "pelanggan sewa R1 adalah Budi".
- Sebuah hal boleh punya lebih dari satu jenis bila memang itu sifat dasarnya
  dan jenis-jenisnya tidak saling turunan, tetapi sebaiknya satu.

**Alternatif**
- *Satu jenis saja, selamanya.* Ditolak: terlalu kaku untuk hal yang memang
  punya dua sifat dasar.
- *Banyak jenis, ditambah dan diakhiri kapan saja.* Ditolak: jenis menjadi
  campuran apa hal itu dan apa yang sedang ia lakukan, dan pertanyaan
  "siapa saja pelanggan Rudi" kehilangan konteksnya.

**Akibat**
- Menjawab pertanyaan terbuka di `01-fakta.md` tentang hal dengan lebih dari
  satu jenis.
- Kamus tidak memuat konsep seperti Pelanggan atau Pasien sebagai jenis; yang
  dimuat adalah sifat rujukan yang menyatakan peran itu.
