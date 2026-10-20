# Pihak

Status: draf

Siapa yang bertindak, memiliki, atau berjanji: orang dan organisasi. Peran
seperti pelanggan, karyawan, dan siswa bukan konsep di sini. Peran dicatat
sebagai rujukan dari hal lain ke sebuah pihak
([`04-konsep`](../../bentuk/04-konsep.md) §2.5, KONSEP-13).

Kamus ini belum memuat sifat apa pun. Belum ada sifat pihak yang dipakai
kasus dari dua domain, termasuk nama ([`isi/README.md`](../README.md) §3).

```uniti
modul uniti/pihak@v0

konsep Pihak
  label.id     Pihak
  arti.id      Orang atau organisasi yang bisa bertindak, memiliki sesuatu,
               atau berjanji kepada pihak lain.
  termasuk.id  Penyewaan: Budi, yang menyewa tenda.
  termasuk.id  Klinik: Klinik Sehat, yang menerima pembayaran pasien.
  tidak_termasuk.id
               Toko: "pelanggan". Itu peran seorang pihak dalam penjualan,
               dicatat sebagai rujukan dari penjualan ke pihaknya.
  tidak_termasuk.id
               Organisasi: jabatan "manajer". Itu kedudukan seseorang di
               dalam kontrak kerja, bukan pihak.
  mirip        http://xmlns.com/foaf/0.1/Agent

konsep Orang
  label.id     Orang
  arti.id      Seorang manusia.
  induk        Pihak
  termasuk.id  Organisasi: karyawan yang terikat kontrak kerja.
  termasuk.id  Sekolah: siswa yang mengikuti kelas.
  tidak_termasuk.id
               Penyewaan: Toko Kemah Ceria, walaupun dimiliki satu orang.
               Toko itu organisasi.
  tidak_termasuk.id
               Loyalitas: akun anggota program poin. Satu orang bisa punya
               lebih dari satu akun.
  mirip        https://schema.org/Person

konsep Organisasi
  label.id     Organisasi
  arti.id      Kumpulan orang yang bertindak bersama sebagai satu pihak,
               misalnya usaha, lembaga, atau perkumpulan.
  induk        Pihak
  termasuk.id  Keuangan: perusahaan yang mencatat pendapatannya.
  termasuk.id  Klinik: klinik yang melayani pasien.
  tidak_termasuk.id
               Keuangan: departemen di dalam perusahaan. Departemen bagian
               dari organisasinya, dan dicatat di modul pemakainya.
  tidak_termasuk.id
               Penyewaan: rombongan penyewa yang datang bersama, tetapi
               tidak bertindak sebagai satu pihak.
  mirip        https://schema.org/Organization
```
