# Barang

Status: draf

Barang yang disimpan, dijual, disewakan, atau dibuat. Kamus hanya memuat
konsep Barang dan rujukan ke barang. Sifat lain, seperti stok, tarif sewa,
atau biaya produksi, ditulis di modul pemakainya dengan "berlaku untuk"
([`04-konsep`](../../bentuk/04-konsep.md) §2.3).

```uniti
modul uniti/barang@v1

konsep Barang
  label.id     Barang
  arti.id      Satu jenis benda yang bisa disimpan, dipindahkan, dijual,
               disewakan, atau dibuat, misalnya "tenda dome 4 orang".
               Banyaknya dicatat di catatan yang menyebut barang itu, bukan
               dengan satu hal untuk setiap benda.
  termasuk.id  Persediaan: tenda yang masuk dan keluar gudang toko.
  termasuk.id  Manufaktur: komponen dan produk jadi di daftar bahan.
  tidak_termasuk.id
               Logistik: layanan pengiriman. Layanan tidak bisa disimpan.
  tidak_termasuk.id
               Loyalitas: poin anggota. Poin adalah angka, bukan benda.
  mirip        https://schema.org/Product

sifat barang : rujukan Barang
  label.id     Barang
  arti.id      Barang yang dimaksud sebuah catatan, misalnya barang yang
               diterima, dijual, atau disewa.
  pribadi      tidak
```
