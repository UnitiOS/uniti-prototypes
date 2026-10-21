# Tabel nama: Indonesia → Inggris

Status: usulan, menunggu tinjauan pemilik (tahap 8.2,
[`keputusan/0055`](../keputusan/0055-dikunci-dalam-bahasa-inggris.md) butir 2)

Tabel ini menetapkan nama Inggris untuk semua yang dibaca mesin, dan istilah
untuk teks. Sesudah disetujui, nama yang dibaca mesin **permanen**. Setiap
penerjemah wajib memakai tabel ini, dan tidak boleh memakai padanan lain.

Bahannya inventaris lengkap dari pembaca notasi dan dokumen. Tabel kata kunci
dan operasi di program sudah dicocokkan satu per satu.

## 0. Cara memilih

1. **Kata Inggris sehari-hari**, satu kata bila bisa. Contohnya `count`, bukan
   `cardinality`, dan `freeze`, bukan `seal`.
2. **Istilah yang sudah umum di bidangnya tetap dipakai**, bila pembaca
   teknis langsung mengenalinya: *valid time*, *recorded time*, *provenance*,
   *tie-breaker*.
3. **Tidak ada dua nama yang mirip untuk dua hal berbeda.** Contohnya, bridge
   `same_as` dan baris contoh `facts as in`, bukan `facts same as`.
4. **Bahasa Inggris Amerika**: *organization*, *behavior*.
5. **Nama pemilik adalah nama diri**, jadi tidak diterjemahkan: `rudi`,
   `kemah-ceria`, `klinik-sehat`. Selain itu, semuanya diterjemahkan.

## 1. Tiga perubahan notasi yang bukan sekadar ganti kata

Ketiganya perlu persetujuan khusus, karena mengubah cara menulis, bukan hanya
katanya.

| No | Sekarang | Usul | Alasan |
|---|---|---|---|
| N1 | Angka `150.000`, `2,5` | `150,000`, `2.5` | Kebiasaan bahasa Inggris. Koma pemisah argumen tetap selalu diikuti spasi, jadi `1,000` tidak tertukar dengan `f(1, 000)` |
| N2 | Jam `09.00`, zona `UTC+5.30` | `09:00`, `UTC+5:30` | Kebiasaan bahasa Inggris |
| N3 | Satuan waktu hanya bentuk tunggal: `3 hari` | Bentuk tunggal dan jamak sama artinya: `1 day`, `3 days` | Bahasa Inggris membedakan tunggal dan jamak. Keduanya menunjuk kode yang sama, seperti `hari` menunjuk `d` sekarang |

Satu lagi, tentang huruf: **D** (diketahui per) menjadi **R**, dari
*recorded*. T tetap T. Di notasi: `T: … R: …`. Alasannya, D tidak punya arti
dalam bahasa Inggris, sedangkan R langsung terbaca sebagai batas waktu
dicatat.

## 2. Kata kunci notasi

| Indonesia | Inggris |
|---|---|
| `modul` | `module` |
| `pakai` | `uses` |
| `konsep` | `concept` |
| `sifat` | `property` |
| `daftar` (kepala daftar pilihan) | `choice_list` |
| `pilihan` (kepala, dan jenis nilai) | `choice` |
| `ke` (di kepala `pilihan` dan `sumbangan`) | `to` |
| `berlaku untuk` | `applies to` |
| `hitungan` | `computed` |
| `bantu` | `helper` |
| `syarat` | `constraint` |
| `sumbangan` (kepala) | `contribution` |
| `sumbangan` (di dalam ungkapan) | `contributions` |
| `contoh` | `example` |
| `ini` | `this` |
| `T` | `T` |
| `aksi_ini` | `this_action` |
| `ya` / `tidak` | `yes` / `no` |
| `jika` / `maka` / `selain itu` | `if` / `then` / `else` |
| `dan` / `atau` / `bukan` | `and` / `or` / `not` |
| `dalam` | `in` |
| `misalkan` | `let` |
| `dengan` | `with` |
| Tag pagar kode `uniti` | `uniti` (tetap) |

## 3. Operasi inti (27) dan nama argumennya

| Indonesia | Inggris | Catatan |
|---|---|---|
| `semua(K, x: …)` | `all(K, x: …)` | |
| `satu` | `single` | |
| `banyaknya` | `count` | |
| `ada` | `exists` | |
| `satuan(u)` | `unit_of(u)` | `unit` sering dipakai sebagai nama sifat |
| `sebelum` | `before_action` | Hanya di syarat. `before` saja mudah dikira perbandingan waktu |
| `tiap` | `each` | |
| `gabung` | `each_merged` | Seperti `each`, hasilnya digabung |
| `kelompokkan(u, menurut: …)` | `group(u, by: …)` | Bagian hasil: `kunci` → `key`, `anggota` → `members` |
| `jumlah` | `sum` | |
| `terkecil` / `terbesar` | `min` / `max` | |
| `semua_benar` | `all_match` | |
| `ada_yang` | `any_match` | |
| `pangkat` | `power` | |
| `kelipatan_bawah(n, ke: m)` | `floor_multiple(n, of: m)` | |
| `rentang` | `range` | Bagian: `mulai` → `start`, `selesai` → `end` |
| `irisan` | `overlap` | |
| `pada` | `at` | |
| `tambah_akhir` | `append` | |
| `selisih(a, b, bulan)` | `difference(a, b, month)` | |
| `lama(r, hari)` | `span(r, day)` | `length` dan `duration` sudah dipakai untuk besaran |
| `deret(r, langkah: …)` | `split(r, step: …)` | |
| `riwayat(x.s, dalam: r)` | `history(x.s, in: r)` | Bagian: `nilai` → `value`, `rentang` → `range` |
| `ubah(u, ke: s)` | `convert(u, to: s)` | |
| `tidak_dapat_dihitung("…")` | `not_computable("…")` | |
| `lipat(u, urut: …, awal: …, langkah: …)` | `fold(u, order_by: …, initial: …, step: …)` | |
| `aksi_ini.pelaku` / `.penyetuju` | `this_action.actor` / `.approver` | |

## 4. Pilihan bentuk

| Indonesia | Inggris |
|---|---|
| Jenis nilai: `teks`, `angka`, `ya_tidak`, `tanggal`, `saat`, `pilihan`, `rujukan` | `text`, `number`, `yes_no`, `date`, `instant`, `choice`, `reference` |
| Nilai antara: `kumpulan`, `rekaman`, `rentang` | `collection`, `record`, `range` |
| Besaran: `uang`, `lama_waktu`, `massa`, `panjang` | `money`, `duration`, `mass`, `length` |
| Arah: `bertambah`, `berkurang`, `tanpa_arah`, `posisi` | `increase`, `decrease`, `no_direction`, `position` (bukan `level`, supaya tidak tertukar dengan tingkat operasi hitung, keputusan 0027) |
| Golongan angka: turunan, penetapan, perkiraan | derived, decided, estimated |
| `tertutup` / `terbuka` / `kode` | `closed` / `open` / `code` |
| `banyak` | `many` |
| `wajib` | `required` |
| Ragam fakta: pernyataan, penggantian, pengakhiran, koreksi, penarikan, penghitaman | statement, replacement, ending, correction, retraction, redaction |
| Kata ragam di baris fakta: `mengganti`, `mengakhiri`, `mengoreksi`, `menarik`, `menghitamkan` | `replaces`, `ends`, `corrects`, `retracts`, `redacts` |

## 5. Bagian kartu dan contoh

| Indonesia | Inggris |
|---|---|
| `label.‹bahasa›` | `label.‹lang›` |
| `arti` | `definition` |
| `termasuk` / `tidak_termasuk` | `includes` / `excludes` |
| `catatan` | `note` |
| `induk` | `parent` |
| `pribadi` | `personal` |
| `pesan` | `message` |
| `sama_persis` / `lebih_luas` / `lebih_sempit` / `mirip` | `same_as` / `broader` / `narrower` / `similar` |
| `aturan:` | `rule:` |
| `pilihan:` | `choices:` |
| `macam`: `hitung` / `terima` / `tolak` | `kind`: `compute` / `accept` / `reject` |
| `nama` (judul contoh) | `title` |
| `penjelasan` | `explanation` |
| `domain`, `zona`, `status`, `alasan`, `pengganti` | `domain`, `zone`, `status`, `reason`, `replaced_by` |
| `status`: `berlaku` / `diganti` | `active` / `replaced` |
| `fakta`, `fakta sama dengan X`, `fakta dicatat …` | `facts`, `facts as in X`, `facts recorded …` |
| `aksi … pelaku … penyetuju …` | `action … actor … approver …` |
| `tanya … T: … D: …` | `ask … T: … R: …` |
| `hasil` | `result` |
| `dicatat` / `berlaku` (di baris fakta) | `recorded` / `valid` |
| Pelaku bawaan `pelaku contoh`, sumber bawaan `contoh` | `example actor`, `example` |

## 6. Hasil dan macam alasan

| Indonesia | Inggris |
|---|---|
| `diterima` | `accepted` |
| `ditolak oleh X, hal y, pada t` | `rejected by X, entity y, at t` |
| `tidak dapat dihitung: ‹macam›` | `not computable: ‹kind›` |
| `kosong` | `empty` |
| `nilai kosong` | `empty value` |
| `bagi nol` | `division by zero` |
| `bukan satu` | `not single` |
| `kumpulan kosong` | `empty collection` |
| `satuan tidak cocok` | `unit mismatch` |
| `perlu dibulatkan` | `needs rounding` |
| `melanggar arah` | `direction violated` |
| `putaran` | `cycle` |
| `waktu terbalik` | `reversed time` |
| `urutan tidak tentu` | `undefined order` |
| `dihitamkan` | `redacted` |
| `dinyatakan aturan` | `declared by rule` |

Urutan dua belas macam alasan tidak berubah.

## 7. Tanggal, waktu, dan satuan

| Indonesia | Inggris |
|---|---|
| Bulan: Januari … Desember; Jan, Feb, Mar, Apr, Mei, Jun, Jul, Agu, Sep, Okt, Nov, Des | January … December; Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec |
| `detik`, `menit`, `jam`, `hari`, `minggu` | `second`, `minute`, `hour`, `day`, `week`, beserta jamaknya (N3). Kodenya tetap `s`, `min`, `h`, `d`, `wk` |
| Kode Uniti `bulan`, `tahun` | `month`, `year`, beserta jamaknya |
| Zona `WIB`, `WITA`, `WIT`, `UTC`, `UTC+7` | Tetap. Ini nama diri |
| Kode luar (`IDR`, `USD`, `kg`, `m`) | Tetap |

## 8. Pemilik cadangan dan alamat bentuk

| Indonesia | Inggris |
|---|---|
| Pemilik `standar` / `uniti` / `contoh` | `standard` / `uniti` / `example` |
| Sifat dasar `standar/jenis` | `standard/type` |
| `standar/teks` … `standar/rujukan` | `standard/text` … `standard/reference` (seperti §4) |
| `standar/jenis_dari` | `standard/subtype_of` |
| `standar/berlaku_untuk` | `standard/applies_to` |
| `standar/merujuk_ke` | `standard/refers_to` |
| `standar/memakai_daftar` | `standard/uses_list` |
| `standar/masuk_daftar` | `standard/in_list` |
| `standar/diganti_oleh` | `standard/replaced_by` |
| `standar/sama_persis`, `lebih_luas`, `lebih_sempit`, `mirip` | `standard/same_as`, `broader`, `narrower`, `similar` |

## 9. Isi: kamus, daftar kode, pustaka

| Indonesia | Inggris |
|---|---|
| `uniti/pihak`: `Pihak`, `Orang`, `Organisasi` | `uniti/party`: `Party`, `Person`, `Organization` |
| `uniti/barang`: `Barang`, sifat `barang` | `uniti/item`: `Item`, sifat `item` |
| `uniti/pembayaran`: `Pembayaran`, `jumlah`, `tanggal`, `cara_bayar`, daftar `CaraBayar` (`tunai`, `transfer`) | `uniti/payment`: `Payment`, `amount`, `date`, `method`, daftar `PaymentMethod` (`cash`, `transfer`) |
| `uniti/satuan`: daftar `Satuan` | `uniti/unit`: daftar `Unit` |
| `uniti/hitung` | `uniti/calc` |
| `rata`, `diurutkan`, `anggota_ke`, `median`, `persentil` | `average`, `sorted`, `member_at`, `median`, `percentile` |
| `bulatkan(n, ke, cara)`, daftar `CaraBulat` (`biasa`, `ke_atas`, `ke_bawah`) | `round(n, to, mode)`, daftar `RoundingMode` (`nearest`, `up`, `down`) |
| `bagi_habis(total, daftar, ke, sisa)`, daftar `CaraSisa` (`pecahan_terbesar`, `ke_awal`, `ke_akhir`); bagian `anggota`, `bobot`, `bagian` | `allocate(total, list, to, remainder)`, daftar `RemainderRule` (`largest_fraction`, `first`, `last`); bagian `member`, `weight`, `share` |
| `ubah_uang(n, ke, kurs)`, `menurut_anggota(daftar)` | `convert_money(n, to, rate)`, `by_member(list)` |
| Modul contoh `contoh/pemakai`: `Kelompok`, `Data`, `Ruang`, `Kurs` | `example/user`: `Group`, `DataPoint`, `Room`, `ExchangeRate` |

Kartu kamus memuat `label.en` dan `label.id`. Bagian lain hanya berbahasa
Inggris.

## 10. Nomor aturan

Angkanya tidak berubah. Yang diganti hanya awalannya.

| Indonesia | Inggris |
|---|---|
| `FAKTA-n` | `FACT-n` |
| `ALAMAT-n` | `ADDRESS-n` |
| `NILAI-n` | `VALUE-n` |
| `KONSEP-n` | `CONCEPT-n` |
| `HUBUNGAN-n` | `RELATION-n` |
| `HITUNG-n` | `CALC-n` |
| `UBAH-n` | `CHANGE-n` |
| `BUKTI-n` | `PROOF-n` |
| `TULIS-n` | `NOTATION-n` |
| Prinsip `P1` … `P12` | Tetap |

## 11. Berkas dan status

| Indonesia | Inggris |
|---|---|
| `00-prinsip.md`, `01-istilah.md` | `00-principles.md`, `01-glossary.md` |
| `bentuk/` | `form/` |
| `01-fakta`, `02-alamat`, `03-nilai`, `04-konsep` | `01-facts`, `02-addresses`, `03-values`, `04-concepts` |
| `05-hubungan`, `06-aturan-hitung`, `07-perubahan`, `08-bukti` | `05-relations`, `06-calculation-rules`, `07-change`, `08-proof` |
| `lampiran/A-tata-tulis.md` | `appendix/A-notation.md` |
| `isi/`, `templat-kartu`, `daftar-kode`, `hitung`, `kamus/` | `content/`, `card-templates`, `code-lists`, `calc`, `vocabulary/` |
| `kamus/pihak`, `barang`, `pembayaran` | `vocabulary/party`, `item`, `payment` |
| `keputusan/` | `decisions/` |
| Status: draf, usulan, dikunci, stabil | draft, proposed, locked, stable |
| Tanda **[sementara]** | **[provisional]** |
| Kata aturan: WAJIB, TIDAK BOLEH, SEBAIKNYA, SEBAIKNYA TIDAK, BOLEH | MUST, MUST NOT, SHOULD, SHOULD NOT, MAY |

## 12. Istilah dalam teks

Istilah di `01-istilah` yang kata Inggrisnya berubah dari kolom lama ditandai *.

| Indonesia | Inggris |
|---|---|
| Standar Uniti, organisasi, domain | Uniti Standard, organization*, domain |
| Bentuk, isi | form, content |
| Kamus | vocabulary* |
| Modul, pemilik, implementasi | module, owner, implementation |
| Hal | entity |
| Fakta, subjek, sifat, nilai | fact, subject, property, value |
| Waktu berlaku, waktu dicatat | valid time, recorded time |
| Asal-usul, identitas | provenance, identifier |
| Jenis, jenis nilai | type, value type* |
| Ragam, sasaran | fact kind, target |
| Pernyataan, penggantian, pengakhiran, koreksi, penarikan, penghitaman | statement*, replacement*, ending, correction, retraction, redaction |
| Data pribadi, alasan | personal data, reason |
| Aksi, pelaku, penyetuju, sumber | action, actor, approver, source |
| Versi acuan | version used* |
| Diketahui per (D) | as of (R)* |
| Besaran, satuan, arah | quantity*, unit, direction |
| Tanggal, saat, zona waktu baku, kode bahasa | date, instant, default time zone, language code* |
| Daftar pilihan, pilihan, daftar terbuka/tertutup, daftar kode | choice list*, choice*, open/closed choice list*, code list |
| Rujukan, rujukan versi | reference, version reference |
| Turunan, penetapan, perkiraan | derived*, decided*, estimated* |
| Hasil hitungan | computed value* |
| Tingkat kesesuaian, uji kesesuaian | conformance level, conformance tests* |
| Alamat, akar | address, root |
| Draf, versi, membekukan, usang, ditarik, memasang | draft, version, freeze*, deprecated, withdrawn, install |
| Konsep, kartu konsep, kartu sifat | concept, concept card, property card |
| Yang termasuk / tidak termasuk | includes / excludes* |
| Induk, konsep turunan, peran | parent, child concept*, role |
| Banyaknya nilai | number of values* (one or many) |
| Wajib, label utama / lain | required, main / other label* |
| Hubungan, hubungan susunan, hubungan makna | relation, structural relation, meaning relation* |
| Berlaku untuk, jembatan | applies to, bridge* |
| Aturan hitung, sifat hitungan, bantu, syarat | calculation rule*, computed property*, helper, constraint |
| Aturan (yang bernomor, misalnya FAKTA-3) | rule |
| Hitungan terbuka / tertutup, sumbangan | open / closed computed property*, contribution |
| Ungkapan, notasi acuan, pengikat, nama antara | expression, reference notation, binding*, local name |
| Kata kunci, bentuk lengkap / ringkas | keyword, full / short form |
| Daftar operasi, inti hitung, pustaka hitung | operation list, core operations*, calculation library* |
| Nilai antara, rentang, pemecah seri, pecahan pasti | intermediate value, range*, tie-breaker, exact fraction* |
| Kosong, tidak dapat dihitung | empty, not computable |
| Susunan modul, proyeksi | module set, projection |
| Penolakan, catatan penolakan | rejection, rejection record |
| Contoh, contoh hitung / terima / tolak | example, compute / accept / reject example* |
| Nama setempat | local id* (bukan *local name*, yang sudah dipakai untuk nama antara) |
| Perilaku berubah | behavior change |
| Jenis perubahan antarversi: tambah, ubah, usang (07 §2.2) | kinds of change between versions: addition, modification, deprecation |
| Kontrak antarversi, antarmodul | contract between versions, between modules |
| Pemakai (modul) | user (of a module) |
| Kata aturan, mengikuti standar | requirement keyword, conform |

## 13. Yang sengaja tidak ada di tabel

- **Nama di kode penghitung acuan** (kelas, fungsi, variabel). Nama itu
  bebas, asal Inggris dan jelas. Penghitung acuan bukan bagian dari standar.
- **Kata laporan penghitung acuan**, seperti `lulus` dan `gagal`. Kata itu
  juga bebas.
- **Nama contoh dan modul di kasus**, seperti `sewa_tiga_malam` dan
  `kertas/*`. Nama itu diterjemahkan oleh penerjemah kasus, satu kali, dan
  dicatat di berkas pemetaannya sendiri.
