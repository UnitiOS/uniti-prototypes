# 0044. Pelengkap arti yang ditemukan penghitung acuan

Tanggal: 2026-10-19
Status: sebagian diganti oleh 0045. Nomor 1 sampai 5 menjadi isi pustaka
hitung. Nomor 10 diperbaiki untuk anggota yang sama persis. `kurs` di nomor 12
menjadi argumen bantu.

**Latar**
Penghitung acuan (`uji/acuan/`) menjalankan aturan hitung persis menurut
dokumen bentuk, dan berhenti di setiap keadaan yang artinya belum ditetapkan.
Di langkah 2 dan 3 ditemukan dua puluh keadaan seperti itu, A1 s.d. A20.
Usulan untuk setiap temuan lebih dulu dijalankan sementara di program. Semua
uji dan semua contoh dokumen bentuk tetap lulus, sehingga usulan itu
ditetapkan di sini. A18 belum diputuskan, karena bergantung pada uji syarat
dan perubahan mundur.

**Keputusan**

*Operasi*
1. **`bulatkan`** (A2). `ke_atas` membulatkan ke bilangan yang lebih besar,
   dan `ke_bawah` ke yang lebih kecil, juga untuk angka negatif: −4,8 kg ke
   kelipatan 0,5 kg menjadi −4,5 kg dengan `ke_atas`, dan −5 kg dengan
   `ke_bawah`.
2. **`bagi_habis`** (A3). Total yang bukan kelipatan `ke` tidak dapat dihitung
   karena perlu dibulatkan. Totalnya dibulatkan dulu dengan `bulatkan`.
3. **`pangkat`** (A4). Hasil pangkat yang bukan bilangan bulat dibulatkan
   biasa ke kelipatan ketelitiannya: `pangkat(2, 0,5, ke: 0,0001)` = 1,4142.
4. **`persentil`** (A5). `p` wajib angka tetap, lebih dari 0 dan paling besar
   1, sehingga diperiksa sebelum aturan dibekukan. Aturan HITUNG-50.
5. **`median`** (A8) hanya untuk angka.
6. **Sama dengan untuk kumpulan** (A9). Bila salah satu kumpulan tidak
   berurutan, urutan tidak dilihat: keduanya sama bila setiap anggota muncul
   sama banyak di keduanya.
7. **`semua_benar` dan `ada_yang`** (A12) selalu menghitung semua anggota,
   berbeda dengan `dan` dan `atau`.

*Waktu*
8. **Rentang terbalik** (A6). `rentang(a, b)` dengan `b` sebelum `a` tidak
   dapat dihitung, dengan macam alasan baru **waktu terbalik**.
9. **Bulan dan tahun hanya untuk tanggal** (A7). Saat tidak digeser dengan
   bulan atau tahun, dan selisih dua saat tidak dihitung dalam bulan atau
   tahun. Tanggal hanya digeser dengan hari utuh, minggu, bulan, atau tahun.
   Selain itu tidak dapat dihitung karena satuan tidak cocok. Aturan HITUNG-53.

*Urutan dan alasan*
10. **Urutan tidak tentu** (A10). Anggota yang bukan hal, di kumpulan yang
    tidak berurutan, tidak punya pemecah seri. Bila urutannya diperlukan,
    misalnya oleh `lipat` dengan `urut` yang seri atau oleh `bagi_habis`,
    hasilnya tidak dapat dihitung dengan macam alasan baru **urutan tidak
    tentu**.
11. **Alasan yang dilaporkan** (A11). Bila beberapa bagian tidak dapat
    dihitung, yang dilaporkan adalah alasan bagian pertama menurut urutan
    hitung: urutan tulisan dari kiri, dan anggota kumpulan menurut urutannya,
    atau menurut pemecah seri bila kumpulan itu tidak berurutan. Aturan
    HITUNG-52.
12. **Yang tidak dipakai tidak dihitung** (A13, A15). `misalkan` hanya
    dihitung bila namanya dipakai, dan `kurs` di `ubah` hanya dihitung bila
    mata uangnya berbeda, seperti cabang `jika` yang tidak terpilih. Aturan
    HITUNG-51.

*Hasil sifat hitungan*
13. **Hal yang belum tergolong** (A19). Sifat hitungan yang ditanyakan untuk
    hal yang pada *T* tidak tergolong ke konsepnya hasilnya kosong, seperti
    sifat tanpa fakta. Aturan HITUNG-54.
14. **Nol tanpa satuan** (A20). Bila hasil sifat hitungan yang berbesaran
    adalah nol tanpa satuan, misalnya `jumlah` atas kumpulan kosong untuk
    total dalam uang, hasilnya tidak dapat dihitung karena satuan tidak
    cocok. Penulis aturan menulis `0 IDR` bila kumpulannya bisa kosong. Aturan
    HITUNG-55.
15. **Contoh "bagi nol"** (A1) di 06 §2.9 diganti dengan harga per unit untuk
    jumlah unit nol. `rata` atas kumpulan kosong tetap bermacam alasan
    kumpulan kosong.

*Fakta*
16. **Koreksi mengambil tempat sasarannya** (A17). Penggantian dan pengakhiran
    atas sebuah fakta berlaku juga untuk koreksi fakta itu. Tarif 100 sejak 1
    Oktober, diganti 150 sejak 1 November, lalu tarif 1 Oktober dikoreksi
    menjadi 120: tarif Oktober 120, tarif November 150.

*Contoh*
17. **Identitas di contoh berurutan menurut nama setempat** (A14),
    dibandingkan huruf demi huruf menurut nomor Unicode-nya, supaya pemecah
    seri memberi hasil yang sama setiap kali contoh dijalankan. Aturan
    BUKTI-31.
18. **Contoh tolak dengan beberapa penolakan** (A16). Satu aksi bisa ditolak
    beberapa kali, untuk hal atau waktu berlaku yang berbeda. Contoh tolak
    lulus bila setiap penolakan berasal dari syarat atau aturan bentuk yang
    disebut, dan, bila hal atau waktu berlaku disebut, minimal satu penolakan
    ada di hal dan waktu itu. Aturan BUKTI-32.

**Alternatif**
- *`ke_atas` dan `ke_bawah` menjauhi dan mendekati nol.* Ditolak: kata "atas"
  dan "bawah" dibaca orang sebagai lebih besar dan lebih kecil, dan begitu
  juga di lembar kerja dan bahasa pemrograman umumnya (*ceiling* dan
  *floor*).
- *`bagi_habis` membulatkan totalnya sendiri.* Ditolak: letak pembulatan
  adalah isi dan wajib tertulis (06 §2.8).
- *Rentang terbalik dibaca sebagai rentang kosong.* Ditolak: tanggal selesai
  sebelum tanggal mulai hampir selalu salah catat, dan tidak boleh hilang
  diam-diam.
- *`misalkan` dihitung lebih dulu, berurutan.* Ditolak: kurs yang tidak
  diperlukan, atau cadangan yang tidak dipakai, akan membuat seluruh hasil
  tidak dapat dihitung.
- *Hal yang belum tergolong menghasilkan tidak dapat dihitung.* Ditolak:
  bagi pembaca, hal yang belum ada pada *T* sama dengan sifat tanpa fakta.
- *Koreksi tidak ikut diganti*, menurut bunyi 01 §2.5 sebelumnya. Ditolak:
  pada November ada dua tarif, padahal koreksi hanya membetulkan angka 1
  Oktober.
- *Contoh tolak wajib menyebut setiap penolakan.* Ditolak: penulis contoh
  harus menebak penolakan yang tidak ada hubungannya dengan yang dicontohkan.

**Akibat**
- `06-aturan-hitung` §2.5 s.d. §2.9; aturan HITUNG-18, 22, dan 23 dilengkapi;
  aturan baru HITUNG-50 s.d. 55. Dua macam alasan baru: waktu terbalik dan
  urutan tidak tentu.
- `01-fakta` §2.5 langkah 3.
- `08-bukti` §2.3, §2.4, dan §4; aturan baru BUKTI-31 dan 32.
- `lampiran/A-tata-tulis` §2.7: `p` di `persentil`.
- Penghitung acuan tidak lagi menandai usulan ini sebagai sementara.
