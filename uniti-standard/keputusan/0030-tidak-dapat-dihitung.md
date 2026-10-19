# 0030. Tidak dapat dihitung, bukan 0

Tanggal: 2026-10-19
Status: diterima

**Latar**
Hitungan bisa gagal: kurs belum dicatat, pembagian dengan nol, atau data yang
belum lengkap. Di percobaan sebelumnya, kegagalan seperti ini sering diam-diam
menjadi 0 atau 1, sehingga angkanya salah tanpa terlihat.

**Keputusan**
- Setiap ungkapan menghasilkan satu dari tiga hal: **nilai**, **kosong**, atau
  **tidak dapat dihitung**.
- Kosong berarti tidak ada nilai. Kosong boleh diperiksa dengan `ada(…)`.
  Kosong yang dipakai untuk menghitung menjadi tidak dapat dihitung.
- Tidak dapat dihitung membawa satu **macam alasan** dari daftar tertutup,
  keterangan dalam bahasa manusia, dan letaknya.
- Tidak dapat dihitung **menular** ke seluruh ungkapan, kecuali di bagian yang
  tidak dihitung, seperti cabang `jika` yang tidak terpilih.
- Tidak dapat dihitung tidak pernah diganti menjadi 0 atau kosong.
- Syarat yang tidak dapat dihitung diperlakukan sebagai tidak terpenuhi.

**Alternatif**
- *Hasil yang gagal dianggap 0 atau kosong.* Ditolak: angka yang salah tanpa
  terlihat lebih berbahaya daripada angka yang tidak ada.
- *Kegagalan menghentikan seluruh perhitungan.* Ditolak: satu kurs yang hilang
  akan menghentikan seluruh laporan. Dengan tidak dapat dihitung per hasil,
  hasil lain tetap terbaca.
- *`ada(…)` juga menangkap semua kegagalan.* Ditolak: kesalahan seperti
  pembagian dengan nol akan ikut tersembunyi.

**Akibat**
- Contoh hitung bisa mengharapkan tidak dapat dihitung, dengan macam alasannya
  (`bentuk/08-bukti.md`).
