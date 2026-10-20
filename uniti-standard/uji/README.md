# Uji

Folder ini berisi uji yang membuktikan bahwa bentuk standar bisa dipakai di
kenyataan, sesuai prinsip P12: universal harus diuji, bukan diklaim
([`00-prinsip.md`](../00-prinsip.md)).

Uji di sini **bukan bagian dari standar**. Hasilnya dipakai untuk menulis,
memperbaiki, dan membekukan dokumen di `bentuk/`.

## Macam uji

| Macam | Artinya |
|---|---|
| **Pemeriksaan angka** | Hasil yang diharapkan dihitung ulang oleh pihak lain, tanpa melihat aturan dan jawabannya |
| **Uji kertas** | Kasus nyata ditulis dengan bentuk standar di atas kertas, untuk menemukan apa yang tidak bisa ditulis |
| **Uji acuan** | Kasus dijalankan oleh penghitung acuan, program kecil yang mengikuti standar persis |
| **Uji skala** | Kasus dijalankan dengan data dalam jumlah besar |
| **Uji implementasi kedua** | Kasus dijalankan oleh implementasi lain; hasilnya harus sama persis |
| **Uji kesesuaian** | Kumpulan contoh resmi yang harus lulus agar sebuah implementasi bisa menyatakan mengikuti standar |

## Daftar uji

| Berkas | Isinya | Macam | Status |
|---|---|---|---|
| [`01-hitung.md`](01-hitung.md) | 38 kasus hitungan dari 12 domain | uji kertas | draf |
| [`periksa/01-hitung.md`](periksa/01-hitung.md) | Pemeriksaan angka uji kertas oleh pemeriksa terpisah | pemeriksaan angka | putaran 1 selesai |
| [`acuan/`](acuan/README.md) | Penghitung acuan: program yang menjalankan aturan hitung persis menurut standar, termasuk ke-38 kasus uji kertas, titik batasnya, dan syarat dengan koreksi mundur | uji acuan | langkah 6 dari 6 selesai |
| [`02-lintas-domain.md`](02-lintas-domain.md) | Tahap 5: bagian bentuk yang belum teruji, terutama perubahan, hubungan, dan kontrak antarversi | uji acuan | selesai |
| [`03-uji-singkat.md`](03-uji-singkat.md) | Tahap 7: apakah standar menyelesaikan masalah prototipe, apakah ada yang hilang, dan apakah masuk akal sebagai satu kesatuan | uji kertas dan uji acuan | selesai |
| `kesesuaian/` | Uji kesesuaian untuk implementasi, per bagian dan per tingkat ([`bentuk/08-bukti.md`](../bentuk/08-bukti.md) §2.9) | uji kesesuaian | belum ditulis |
