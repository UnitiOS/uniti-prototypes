# Pembayaran

Status: draf

Uang yang berpindah dari satu pihak ke pihak lain. Jumlahnya **tanpa
arah**, karena pembayaran yang sama adalah uang keluar bagi pembayarnya dan
uang masuk bagi penerimanya
([`03-nilai`](../../bentuk/03-nilai.md) §2.3). Modul pemakainya menentukan
arahnya dengan sifatnya sendiri, misalnya pinjaman atau sewa yang dibayar.

Hanya jumlah yang wajib. Tanggal dan cara bayar boleh dicatat, tetapi tidak
wajib, karena tidak semua kasus mencatatnya.

```uniti
modul uniti/pembayaran@v1

konsep Pembayaran
  label.id     Pembayaran
  arti.id      Uang yang berpindah dari satu pihak ke pihak lain, sekali,
               dengan jumlah tertentu.
  termasuk.id  Klinik: pasien membayar kunjungan dengan BPJS.
  termasuk.id  Pinjaman: peminjam membayar cicilan bulan ini.
  tidak_termasuk.id
               Langganan: tagihan bulanan. Tagihan adalah permintaan untuk
               membayar, dan uangnya belum berpindah.
  tidak_termasuk.id
               Keuangan: pendapatan yang diakui setiap bulan dari sebuah
               kontrak. Pengakuan pendapatan tidak memindahkan uang.
  mirip        https://schema.org/PayAction

sifat jumlah : angka (uang, tanpa_arah)
  label.id     Jumlah
  arti.id      Banyaknya uang yang dibayar. Tidak pernah negatif.
  pribadi      tidak

sifat tanggal : tanggal
  label.id     Tanggal bayar
  arti.id      Hari uang dibayar.
  pribadi      tidak

daftar CaraBayar, terbuka
  label.id     Cara bayar
  arti.id      Cara uang dibayar. Siapa pun boleh menambah cara bayar di
               modulnya sendiri.
  pilihan:
    tunai
    transfer

sifat cara_bayar : pilihan CaraBayar
  label.id     Cara bayar
  arti.id      Cara uang sebuah pembayaran dibayar.
  pribadi      tidak

berlaku untuk Pembayaran:
  jumlah       wajib
  tanggal
  cara_bayar
```
