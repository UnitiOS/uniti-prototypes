# 0008. Hasil hitungan bukan fakta

Tanggal: 2026-10-17
Status: diterima

**Latar**
Angka seperti saldo atau jumlah stok diturunkan dari fakta. Bila angka itu
juga dicatat sebagai fakta, akan ada dua kebenaran yang bisa saling
bertentangan.

**Keputusan**
- Hasil hitungan bukan fakta dan tidak pernah menjadi sumber kebenaran.
- Hasil hitungan boleh **disimpan**, misalnya di database turunan, untuk
  mempercepat pembacaan, asalkan:
  - dari fakta, aturan, dan waktu yang sama, hasilnya selalu sama;
  - ia boleh dibuang dan dihitung ulang kapan saja;
  - setiap hasil bisa ditelusuri ke fakta yang membentuknya;
  - setiap hasil menyebut pada dua waktu mana ia dihitung.
- Bentuk lengkapnya ditulis bersama aturan hitung (tahap 4).

**Alternatif**
- *Hasil hitungan dicatat sebagai fakta.* Ditolak karena alasan di atas.

**Akibat**
- Dokumen `06-aturan-hitung.md` memuat bentuk hasil hitungan.
