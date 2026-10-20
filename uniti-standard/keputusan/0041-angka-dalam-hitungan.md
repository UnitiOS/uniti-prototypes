# 0041. Angka dalam hitungan: pecahan pasti, pembulatan tertulis, satuan ikut dihitung

Tanggal: 2026-10-19
Status: sebagian diganti oleh 0045. `bagi_habis` dan cara pembulatan menjadi
isi pustaka hitung, dan pangkat pecahan keluar dari daftar operasi.

**Latar**
Uji kertas (`uji/01-hitung.md`, temuan T7 sampai T10) menunjukkan bahwa angka
desimal saja tidak cukup: 1.000.000 ÷ 3 tidak bisa ditulis sebagai desimal
berujung, dan pembagian yang dibulatkan sendiri-sendiri kehilangan atau
menambah satu rupiah.

**Keputusan**
- Di dalam aturan, angka dihitung sebagai **pecahan pasti**.
- Nilai sifat hitungan wajib bisa ditulis sebagai desimal berujung. Bila
  tidak, aturannya wajib membulatkan; tanpa itu, hasilnya tidak dapat
  dihitung.
- Pembulatan selalu menyebut kelipatan dan caranya. Letak pembulatan, per
  baris atau di akhir, adalah isi dan wajib tertulis.
- `bagi_habis` membagi tanpa ada yang hilang, dengan cara pemberian sisa yang
  dinyatakan.
- `pangkat` dengan pangkat yang bukan bilangan bulat wajib menyebut
  ketelitiannya.
- Satuan ikut dihitung: tambah, kurang, dan perbandingan hanya untuk satuan
  yang sama; kali dan bagi menggabungkan satuan.

**Alternatif**
- *Desimal dengan banyak angka di belakang koma yang tetap.* Ditolak: dua
  implementasi dengan ketelitian berbeda memberi angka berbeda, dan urutan
  menjumlah bisa mengubah hasil.
- *Pembulatan otomatis menurut mata uang.* Ditunda menjadi pertanyaan
  terbuka, bersama ketelitian angka di `bentuk/03-nilai.md`.

**Akibat**
- Mesin melaporkan aturan yang memakai pembagian tanpa pembulatan di
  ujungnya.
- Tarif harian bersatuan uang per hari, sehingga tarif × lama bersatuan uang.
