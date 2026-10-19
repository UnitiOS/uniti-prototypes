# 0015. Tanggal dan saat

Tanggal: 2026-10-17
Status: diterima

**Latar**
"Berlaku sejak 1 November" dan "dibayar pukul 09.00 WIB" adalah dua macam
waktu yang berbeda. Bila keduanya dicampur, sebuah fakta bisa terbaca berlaku
di hari yang berbeda oleh pembaca di zona waktu yang berbeda.

**Keputusan**
- **Tanggal** (hari kalender, tanpa jam) dan **saat** (titik waktu persis,
  selalu dengan zona waktu) adalah dua jenis nilai yang berbeda.
- **Waktu berlaku** boleh berupa tanggal atau saat. Sifat boleh menetapkan
  salah satunya.
- Tanggal yang dibandingkan dengan saat dibaca sebagai **awal hari menurut zona
  waktu baku organisasi** yang mencatatnya.
- **Waktu dicatat** selalu berupa saat.

**Alternatif**
- *Semua waktu berupa saat.* Ditolak: "tanggal lahir 12 Maret" tidak punya jam,
  dan memberinya jam 00.00 di zona tertentu membuatnya bergeser di zona lain.
- *Semua waktu berlaku berupa tanggal.* Ditolak: sebagian kejadian butuh
  ketelitian jam, misalnya pembayaran atau kedatangan.

**Akibat**
- Setiap organisasi wajib menetapkan zona waktu baku. Cara mencatat dan
  mengubahnya, serta organisasi dengan beberapa zona waktu, masih terbuka.
