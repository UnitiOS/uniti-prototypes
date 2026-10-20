# Istilah

Status: draf

Setiap istilah di standar ini dipakai dengan arti di bawah, dan hanya dengan
arti itu. Istilah baru ditambahkan ke sini **sebelum** dipakai di dokumen lain.
Istilah yang masih ditandai *(sementara)* akan ditegaskan di dokumen bentuk
yang disebut di kolom terakhir.

## Istilah umum

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Standar Uniti** | Uniti Standard | Bentuk bersama untuk mencatat fakta, pengetahuan, dan logika organisasi, beserta isi bersamanya yang pertama | `00-prinsip` |
| **Organisasi** | organisation | Siapa pun yang mencatat kegiatannya: usaha, klinik, sekolah, lembaga, komunitas | — |
| **Domain** | domain | Satu bidang kegiatan dengan kebutuhannya sendiri, misalnya penyewaan, kesehatan, pendidikan | — |
| **Bentuk** | form | Cara mencatat apa pun, yang sama untuk semua domain. Lapis yang distandarkan secara ketat | `00-prinsip` |
| **Isi** | content | Apa pun yang ditulis dalam bentuk: konsep, sifat, aturan hitung, contoh. Kamus dan modul adalah isi | `00-prinsip` |
| **Kamus** | shared vocabulary | Isi yang dipakai bersama oleh banyak organisasi di banyak domain | `isi/README` |
| **Modul** | module | Satu wadah isi milik satu pemilik, dengan versi. Kamus juga disampaikan sebagai modul | v0.2 (`keputusan/0048`) |
| **Pemilik** | owner | Pihak yang berhak menulis isi di bawah sebuah alamat | v0.2 (`keputusan/0048`) |
| **Implementasi** | implementation | Perangkat lunak yang melaksanakan standar | `00-prinsip` |

## Fakta

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Hal** | entity | Apa pun yang bisa dibicarakan: orang, barang, kejadian, janji, dokumen. Setiap hal punya identitas sendiri | `bentuk/01-fakta` |
| **Fakta** | fact | Satu pernyataan tentang satu hal: subjek, sifat, dan nilai, beserta waktu dan asal-usulnya | `bentuk/01-fakta` |
| **Subjek** | subject | Hal yang dibicarakan oleh sebuah fakta | `bentuk/01-fakta` |
| **Sifat** | property | Apa yang dikatakan tentang subjek, misalnya nama, harga, atau pelanggannya | `bentuk/01-fakta` |
| **Nilai** | value | Isi sebuah sifat untuk satu subjek: teks, angka, tanggal, atau hal lain yang dirujuk | `bentuk/03-nilai` |
| **Waktu berlaku** | valid time | Sejak kapan sebuah fakta benar di dunia | `bentuk/01-fakta` |
| **Waktu dicatat** | recorded time | Sejak kapan sebuah fakta diketahui dan dicatat | `bentuk/01-fakta` |
| **Asal-usul** | provenance | Siapa yang menyatakan sebuah fakta, lewat aksi apa, dan dari sumber apa | `bentuk/01-fakta` |
| **Identitas** | identifier | Kode acak, unik di seluruh dunia, dan permanen untuk sebuah hal, atau untuk sebuah fakta | `bentuk/01-fakta` |
| **Jenis** | type | Sifat dasar milik bentuk yang menyatakan konsep tempat sebuah hal tergolong | `bentuk/01-fakta` |
| **Ragam** | fact kind | Apa yang dilakukan sebuah fakta terhadap fakta lain. Daftarnya tertutup: pernyataan, penggantian, pengakhiran, koreksi, penarikan, penghitaman | `bentuk/01-fakta` |
| **Sasaran** | target | Fakta lama yang disentuh oleh fakta yang ragamnya bukan pernyataan | `bentuk/01-fakta` |
| **Pernyataan** | assertion | Ragam fakta yang tidak menyentuh fakta lain | `bentuk/01-fakta` |
| **Penggantian** | supersession | Ragam fakta: sasaran dulu benar, dan sejak waktu berlaku fakta ini nilainya diganti | `bentuk/01-fakta` |
| **Pengakhiran** | ending | Ragam fakta: sasaran dulu benar, dan sejak waktu berlaku fakta ini ia tidak berlaku lagi | `bentuk/01-fakta` |
| **Koreksi** | correction | Ragam fakta: sasaran tidak pernah benar, dan fakta ini menggantikannya sepenuhnya | `bentuk/01-fakta` |
| **Penarikan** | retraction | Ragam fakta: sasaran tidak pernah benar, dan tidak ada penggantinya | `bentuk/01-fakta` |
| **Penghitaman** *[sementara]* | redaction | Ragam fakta: sasaran tetap berlaku, tetapi nilainya tidak boleh dibaca lagi | `bentuk/01-fakta` |
| **Data pribadi** *[sementara]* | personal data | Tanda pada sebuah sifat bahwa nilainya menyangkut pribadi seseorang dan boleh dihitamkan | `bentuk/04-konsep` |
| **Alasan** | reason | Kenapa sebuah fakta dikoreksi, ditarik, atau dihitamkan. Daftarnya terbuka, di kamus | `bentuk/01-fakta` |
| **Aksi** | action | Satu tindakan pencatatan yang mencatat satu atau beberapa fakta sekaligus, beserta asal-usulnya | `bentuk/01-fakta` |
| **Pelaku** | actor | Hal yang menyatakan fakta-fakta dalam sebuah aksi: orang, AI, atau mesin | `bentuk/01-fakta` |
| **Penyetuju** | approver | Hal yang menyetujui dan bertanggung jawab atas sebuah aksi, bila berbeda dari pelaku | `bentuk/01-fakta` |
| **Sumber** | source | Dari mana fakta-fakta sebuah aksi datang. Daftarnya terbuka, di kamus | `bentuk/01-fakta` |
| **Versi acuan** | stated-under version | Versi modul yang dipakai saat sebuah fakta dinyatakan | `bentuk/01-fakta` |
| **Diketahui per** | as of | Batas waktu dicatat yang dipakai saat membaca fakta | `bentuk/01-fakta` |
| **Jenis nilai** | datatype | Macam sebuah nilai. Daftarnya tertutup: teks, angka, ya/tidak, tanggal, saat, pilihan, rujukan | `bentuk/03-nilai` |
| **Besaran** | quantity kind | Macam ukuran sebuah angka, misalnya uang, massa, lama waktu. Ditetapkan oleh sifat | `bentuk/03-nilai` |
| **Satuan** | unit | Cara mengukur sebuah besaran, misalnya IDR, kg, hari. Dibawa oleh setiap nilai | `bentuk/03-nilai` |
| **Arah** | direction | Arti angka positif pada sebuah sifat angka: bertambah, berkurang, tanpa arah, atau posisi | `bentuk/03-nilai` |
| **Tanggal** | date | Satu hari kalender, tanpa jam | `bentuk/03-nilai` |
| **Saat** | instant | Satu titik waktu yang persis, selalu dengan zona waktunya | `bentuk/03-nilai` |
| **Zona waktu baku** | default time zone | Zona waktu sebuah organisasi, dipakai untuk membaca tanggal sebagai awal hari | `bentuk/03-nilai` |
| **Kode bahasa** | language tag | Kode bahasa sebuah teks menurut BCP 47, misalnya `id` atau `en` | `bentuk/03-nilai` |
| **Daftar pilihan** | value set | Sekumpulan pilihan yang diizinkan, dengan alamatnya sendiri. Terbuka atau tertutup | `bentuk/03-nilai` |
| **Daftar terbuka** | open value set | Daftar pilihan yang boleh ditambah siapa pun, di modulnya sendiri | `bentuk/03-nilai` |
| **Daftar tertutup** | closed value set | Daftar pilihan yang hanya boleh ditambah pemiliknya | `bentuk/03-nilai` |
| **Rujukan** | reference | Jenis nilai berupa identitas sebuah hal lain | `bentuk/03-nilai` |
| **Turunan** | derivation | Golongan angka yang dihitung pasti dari fakta oleh aturan hitung | `bentuk/06-aturan-hitung` |
| **Penetapan** | determination | Golongan angka atau nilai yang dipilih seseorang, misalnya pembayaran ini melunasi faktur yang mana. Dicatat sebagai fakta | `bentuk/06-aturan-hitung` |
| **Perkiraan** | estimate | Golongan angka hasil model, tebakan, atau pencarian solusi. Dicatat sebagai fakta dengan pelaku mesin atau AI | `bentuk/06-aturan-hitung` |
| **Tingkat kesesuaian** | conformance level | Tingkat operasi hitung yang didukung sebuah implementasi: 1 dasar, 2 urut dan lipat, 3 rekursi | `bentuk/06-aturan-hitung` |
| **Hasil hitungan** | derived value | Angka yang diturunkan dari fakta oleh aturan hitung. Bukan fakta | `bentuk/06-aturan-hitung` |

## Alamat dan perubahan

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Alamat** | address (IRI) | Nama unik dan permanen untuk sebuah pemilik, modul, konsep, sifat, atau pilihan, yang memuat pemiliknya | `bentuk/02-alamat` |
| **Akar** *[sementara]* | root | Awal alamat yang sama untuk seluruh ekosistem. Untuk sementara `https://uniti.example` | `bentuk/02-alamat` |
| **Pilihan** | permissible value | Satu nilai dari sebuah daftar pilihan, dengan alamatnya sendiri | `bentuk/03-nilai` |
| **Rujukan versi** | version reference | Alamat modul ditambah satu nomor versi yang persis, misalnya `rudi/penyewaan@v3` | `bentuk/02-alamat` |
| **Draf** | draft | Isi yang sedang ditulis dan belum dibekukan. Belum bagian dari ekosistem | `bentuk/07-perubahan` |
| **Versi** | version | Satu keadaan sebuah modul yang sudah dibekukan dan tidak pernah berubah lagi | `bentuk/07-perubahan` |
| **Membekukan** | seal | Menjadikan sebuah versi tetap, setelah semua pemeriksaannya lulus | `bentuk/07-perubahan` |
| **Usang** | deprecated | Tanda bahwa sebuah alamat tidak dianjurkan lagi, dengan menyebut penggantinya bila ada | `bentuk/07-perubahan` |
| **Ditarik** | withdrawn | Tanda bahwa sebuah versi tidak boleh dipakai atau dipasang lagi karena kesalahan serius; tetap terbaca | `bentuk/07-perubahan` |
| **Memasang** | install | Memakai satu versi modul di sebuah organisasi untuk mencatat dan membaca fakta. Isi dan hubungan sebuah modul hanya berlaku bagi organisasi yang memasangnya | v0.2 (`keputusan/0048`) |

## Isi

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Konsep** | concept (class) | Satu golongan hal, misalnya "transaksi" atau "orang" | `bentuk/04-konsep` |
| **Kartu konsep** | concept card | Keterangan baku sebuah konsep: alamat, label, arti, yang termasuk, yang tidak termasuk, induk, sifat, jembatan | `bentuk/04-konsep` |
| **Kartu sifat** | property card | Keterangan baku sebuah sifat: alamat, label, arti, jenis nilai, banyaknya nilai, tanda data pribadi, dan lainnya | `bentuk/04-konsep` |
| **Yang termasuk** / **yang tidak termasuk** | examples / non-examples | Hal nyata yang tergolong, atau mirip tetapi tidak tergolong, ke sebuah konsep. Bukan *contoh* dalam arti bukti | `bentuk/04-konsep` |
| **Induk** | parent (superclass) | Konsep yang lebih umum dari sebuah konsep turunan. Paling banyak satu | `bentuk/04-konsep` |
| **Konsep turunan** | subclass | Konsep yang menyatakan sebuah induk, dan mewarisi semua sifatnya | `bentuk/04-konsep` |
| **Peran** | role | Kedudukan sebuah hal terhadap hal lain, misalnya pelanggan atau karyawan. Dicatat sebagai rujukan, bukan sebagai jenis | `bentuk/04-konsep` |
| **Banyaknya nilai** | cardinality | Apakah sebuah sifat memegang satu atau banyak nilai pada satu waktu | `bentuk/04-konsep` |
| **Wajib** (sifat) | required | Sifat yang harus punya nilai untuk hal dari sebuah konsep. Diperiksa per aksi | `bentuk/04-konsep` |
| **Label utama** / **label lain** | preferred / alternative label | Satu nama utama per bahasa, dan nama-nama lain yang boleh dipakai | `bentuk/04-konsep` |
| **Label** | label | Nama sebuah konsep atau sifat dalam bahasa manusia tertentu | `bentuk/04-konsep` |
| **Hubungan** | relation | Cara satu isi menunjuk isi lain. Daftarnya tertutup, dalam dua golongan: susunan dan makna | `bentuk/05-hubungan` |
| **Hubungan susunan** | structural relation | Jenis dari, berlaku untuk, merujuk ke, memakai daftar, masuk daftar | `bentuk/05-hubungan` |
| **Hubungan makna** | semantic relation | Diganti oleh, dan empat jembatan | `bentuk/05-hubungan` |
| **Berlaku untuk** | applies to | Hubungan yang menyatakan sebuah sifat boleh dipakai untuk hal dari sebuah konsep, dan apakah ia wajib | `bentuk/05-hubungan` |
| **Jembatan** | mapping | Keterangan bahwa sebuah isi sama persis, lebih luas, lebih sempit, atau mirip artinya dengan isi di standar luar atau di modul lain | `bentuk/05-hubungan` |
| **Daftar kode** | code list | Daftar nilai baku dari standar luar yang dipakai langsung, misalnya kode mata uang. Selalu tertutup, dan pilihannya kode aslinya | `03-nilai` §2.6, `isi/daftar-kode` |
| **Aturan hitung** | derivation rule | Cara sebuah nilai diturunkan dari fakta. Berupa sifat hitungan, bantu, syarat, atau sumbangan | `bentuk/06-aturan-hitung` |
| **Sifat hitungan** | derived property | Sifat yang nilainya selalu dihitung dari aturannya, dibaca seperti sifat lain, dan tidak pernah dicatat | `bentuk/06-aturan-hitung` |
| **Bantu** | helper | Aturan untuk hasil antara, yang hanya dipakai oleh aturan lain | `bentuk/06-aturan-hitung` |
| **Syarat** | constraint | Aturan ya/tidak untuk sebuah konsep, yang diperiksa per aksi. Aksi yang membuatnya tidak terpenuhi ditolak | `bentuk/06-aturan-hitung` |
| **Hitungan terbuka** / **tertutup** | open / closed derivation | Sifat hitungan yang boleh, atau tidak boleh, menerima sumbangan dari modul lain | `bentuk/06-aturan-hitung` |
| **Sumbangan** | contribution | Bagian dari hitungan terbuka milik orang lain, ditulis di modul penyumbangnya | `bentuk/06-aturan-hitung` |
| **Ungkapan** | expression | Isi sebuah aturan, disusun hanya dari operasi inti dan aturan hitung lain | `bentuk/06-aturan-hitung` |
| **Notasi acuan** | reference notation | Cara menulis aturan, contoh, dan kartu yang dipakai di dokumen standar dan di uji kesesuaian | `lampiran/A-tata-tulis` |
| **Pengikat** | binder | Nama yang diberikan kepada setiap anggota kumpulan di dalam sebuah operasi, misalnya `s` di `s: s.jumlah` | `lampiran/A-tata-tulis` |
| **Nama antara** | local name (in a rule) | Nama yang hanya berlaku di dalam satu aturan: pengikat, `misalkan`, atau parameter | `lampiran/A-tata-tulis` |
| **Kata kunci** | keyword | Kata yang artinya tetap di notasi acuan, seperti `jika`, `ini`, dan nama operasi, sehingga tidak boleh dipakai sebagai nama antara | `lampiran/A-tata-tulis` |
| **Bentuk lengkap** / **bentuk ringkas** | full / short form | Cara menulis kartu dan aturan: lengkap dengan semua bagian kartunya untuk modul yang dibekukan, atau hanya kepala dan ungkapannya untuk kutipan | `lampiran/A-tata-tulis` |
| **Daftar operasi** | operation list | Daftar tertutup operasi yang boleh dipakai aturan hitung, dibagi tiga tingkat. Disebut juga inti hitung | `bentuk/06-aturan-hitung` |
| **Inti hitung** | computation core | Operasi yang menjadi bentuk: tidak bisa ditulis dari operasi lain, dan tidak memuat pilihan cara | `bentuk/06-aturan-hitung` |
| **Pustaka hitung** | computation library | Cara hitung yang ditulis sebagai bantu tanpa konsep di modul kamus, hanya dengan inti hitung. Isi, bukan bentuk | `bentuk/06-aturan-hitung` |
| **Nilai antara** | intermediate value | Kumpulan, rekaman, atau rentang yang dipakai di dalam aturan. Tidak pernah menjadi nilai sifat | `bentuk/06-aturan-hitung` |
| **Rentang** | interval | Dari satu waktu sampai sebelum waktu lain (setengah terbuka) | `bentuk/06-aturan-hitung` |
| **Pemecah seri** | tie-breaker | Urutan baku untuk anggota yang sama: waktu berlaku, waktu dicatat, lalu identitas | `bentuk/06-aturan-hitung` |
| **Pecahan pasti** | exact rational | Cara angka dihitung di dalam aturan, tanpa pembulatan, misalnya tepat sepertiga | `bentuk/06-aturan-hitung` |
| **Kosong** | empty | Hasil ungkapan bila tidak ada nilai, misalnya sifat tanpa fakta | `bentuk/06-aturan-hitung` |
| **Tidak dapat dihitung** | not computable | Hasil yang tidak bisa ditentukan, beserta macam alasan, keterangan, dan letaknya. Tidak pernah menjadi 0 | `bentuk/06-aturan-hitung` |
| **Susunan modul** | module set | Versi persis modul-modul yang menentukan sebuah hasil hitungan | `bentuk/06-aturan-hitung` |
| **Proyeksi** | projection | Hasil hitungan yang disimpan untuk mempercepat pembacaan. Boleh dibuang dan dibangun ulang | `bentuk/06-aturan-hitung` |
| **Penolakan** | rejection | Keterangan bahwa sebuah aksi ditolak, oleh syarat apa, dari modul mana, dan kenapa | `bentuk/06-aturan-hitung` |
| **Catatan penolakan** | rejection record | Catatan tentang aksi yang ditolak. Bisa dibaca kembali, tetapi bukan fakta | `bentuk/06-aturan-hitung` |
| **Contoh** | example | Beberapa fakta, ditambah satu pertanyaan atau satu aksi, dan hasil yang harus keluar darinya, sebagai bukti bahwa logika sebuah isi benar | `bentuk/08-bukti` |
| **Contoh hitung** / **terima** / **tolak** | computation / acceptance / rejection example | Tiga macam contoh: hasil sebuah sifat hitungan; aksi yang diterima; aksi yang ditolak oleh syarat tertentu | `bentuk/08-bukti` |
| **Nama setempat** | local name | Nama sebuah hal yang hanya berlaku di dalam satu contoh, sebagai ganti identitas | `bentuk/08-bukti` |
| **Perilaku berubah** | behaviour change | Laporan mesin bahwa sebuah contoh dari versi lama tidak lulus lagi di versi baru, dan ditandai diganti | `bentuk/08-bukti` |
| **Uji kesesuaian** | conformance suite | Kumpulan contoh milik standar untuk menguji apakah sebuah implementasi mengikuti standar | `bentuk/08-bukti` |

## Aturan

| Istilah | Inggris | Arti | Ditegaskan di |
|---|---|---|---|
| **Kata aturan** | requirement keyword | WAJIB, TIDAK BOLEH, SEBAIKNYA, SEBAIKNYA TIDAK, BOLEH | `00-prinsip` §6 |
| **Mengikuti standar** | conformance | Keadaan isi atau perangkat lunak yang memenuhi semua aturan WAJIB dan TIDAK BOLEH | `00-prinsip` §7 |
