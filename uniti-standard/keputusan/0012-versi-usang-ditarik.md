# 0012. Versi berurutan; usang dan ditarik tanpa menghapus

Tanggal: 2026-10-17
Status: diterima

**Latar**
Isi berubah dari versi ke versi. Perlu ditentukan cara memberi nomor versi,
cara mengetahui seberapa besar sebuah perubahan, dan cara mempensiunkan sesuatu
tanpa merusak yang bergantung padanya.

**Keputusan**
- Versi diberi **nomor urut sederhana** (1, 2, 3, …). **Jenis perubahan**
  (tambah, ubah, usang) dihitung mesin dengan membandingkan dua versi.
- **Tidak ada hapus.** Alamat yang sudah dibekukan tetap ada di setiap versi
  berikutnya.
- Konsep, sifat, pilihan, atau modul boleh ditandai **usang**, dengan menyebut
  penggantinya.
- Versi boleh ditandai **ditarik** bila ada kesalahan serius. Versi itu tidak
  bisa dipakai atau dipasang lagi, tetapi tetap terbaca.
- Usang dan ditarik adalah pernyataan pemilik yang dicatat, bukan suntingan
  atas versinya.

**Alternatif**
- *Nomor semantik (1.2.0) yang dinyatakan pembuat.* Ditolak: pembuat bisa
  keliru menilai perubahannya, sedangkan hitungan mesin tidak.
- *Mengizinkan penghapusan.* Ditolak: merusak isi lain dan fakta yang
  bergantung pada alamat itu.

**Akibat**
- Perlu catatan milik ekosistem untuk menyimpan penanda usang dan ditarik
  (dibahas bersama kepemilikan).
