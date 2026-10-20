"""Uji untuk isi: daftar kode satuan, bentuk lengkap, dan kamus pertama.

Daftar di dokumen isi dan tabel di program wajib sama, supaya kode yang
ditambahkan di isi tidak diam-diam berbeda dengan yang dihitung program.
"""

import re
import unittest
from pathlib import Path

from program import lengkap
from program.baca import Daftar, Konsep, baca
from program.contoh import jalankan
from program.nilai import KesalahanTulisan, angka, tabel_satuan
from program.susunan import Susunan

ISI = Path(__file__).parents[3] / "isi"
DAFTAR_KODE = (ISI / "daftar-kode.md").read_text(encoding="utf-8")
SEMUA_ISI = [p.read_text(encoding="utf-8") for p in sorted(ISI.rglob("*.md"))]
KAMUS_17 = (Path(__file__).parents[1] / "kasus" / "17-kamus.md").read_text(encoding="utf-8")


def susun(*teks):
    return Susunan([m for t in teks for m in baca(t, markdown=True)])


class DaftarKode(unittest.TestCase):
    def test_tabel_dokumen_sama_dengan_program(self):
        baris = re.findall(r"^\| `([A-Za-z0-9]+)` \| (\w+) \| `([a-z0-9A-Z]+)` \|",
                           DAFTAR_KODE, re.MULTILINE)
        dokumen = {kode: (tulis, besaran) for kode, besaran, tulis in baris}
        self.assertEqual(dokumen, tabel_satuan())

    def test_pilihan_modul_sama_dengan_program(self):
        daftar = susun(DAFTAR_KODE).semua_modul()[0].isi["Satuan"]
        self.assertIsInstance(daftar, Daftar)
        self.assertTrue(daftar.kode)
        self.assertFalse(daftar.terbuka)
        self.assertEqual(sorted(daftar.pilihan), sorted(tabel_satuan()))

    def test_kode_di_luar_daftar_bukan_satuan(self):
        with self.assertRaisesRegex(KesalahanTulisan, "satuan tidak dikenal"):
            angka("10 EUR")

    def test_kode_hanya_di_daftar_kode(self):  # ALAMAT-2
        with self.assertRaisesRegex(KesalahanTulisan, "ALAMAT-2"):
            baca("modul a/b@v1\n\ndaftar MataUang, tertutup\n  pilihan:\n    IDR\n")
        with self.assertRaisesRegex(KesalahanTulisan, "ALAMAT-2"):
            baca("modul a/b@v1\n\ndaftar Kode, kode\n  pilihan:\n    in_i\n")

    def test_daftar_kode_tidak_bisa_ditambah_pihak_lain(self):  # NILAI-13
        lain = "```uniti\nmodul a/b@v1\n  pakai uniti/satuan@v1\n\npilihan eur ke uniti/satuan/Satuan\n```\n"
        with self.assertRaisesRegex(KesalahanTulisan, "NILAI-13"):
            susun(DAFTAR_KODE, lain)


_KURS = """```uniti
modul a/kurs@v1
  pakai uniti/satuan@v1

konsep Tarif

sifat per : pilihan Satuan
sifat harga : angka (uang/lama_waktu, posisi)

hitungan Tarif.harian : ya_tidak, tertutup:
  ini.per = satuan(1 hari) dan satuan(ini.harga × 1 hari) = IDR

contoh tarif_harian
  macam        hitung
  nama         Tarif per hari
  penjelasan   Satuan ditulis hari di notasi acuan, kodenya d.
  zona         WIB
  fakta        dicatat 1 Okt 2026 09.00
    t  jenis  Tarif           berlaku 1 Okt 2026
    t  per    {per}           berlaku 1 Okt 2026
    t  harga  50.000 IDR/hari berlaku 1 Okt 2026
  tanya        t.harian   T: 1 Okt 2026   D: 1 Okt 2026 10.00
  hasil        ya
```
"""


class SatuanSebagaiNilai(unittest.TestCase):
    def jalan(self, per):
        return jalankan(susun(DAFTAR_KODE, _KURS.replace("{per}", per)))

    def test_ditulis_seperti_notasi_atau_kodenya(self):
        for per in ("hari", "d", "uniti/satuan/d"):
            with self.subTest(per=per):
                (lap,) = [x for x in self.jalan(per) if x.contoh == "a/kurs/tarif_harian"]
                self.assertEqual(lap.status, "lulus", lap.keterangan)

    def test_kode_yang_tidak_ada(self):  # NILAI-14
        (lap,) = [x for x in self.jalan("EUR") if x.contoh == "a/kurs/tarif_harian"]
        self.assertEqual(lap.status, "kesalahan tulisan")
        self.assertIn("EUR", lap.keterangan)


def modul_isi():
    return [m for t in SEMUA_ISI for m in baca(t, markdown=True)
            if m.alamat.startswith("uniti/")]


class BentukLengkap(unittest.TestCase):
    def test_semua_modul_isi_lengkap(self):  # TULIS-17
        for m in modul_isi():
            with self.subTest(modul=m.nama_lengkap):
                self.assertEqual(lengkap.periksa(m), [])

    def test_bentuk_ringkas_tidak_lengkap(self):
        (m,) = baca("modul a/b@v1\n\nkonsep Sewa\n\nhitungan Sewa.n : angka (posisi), tertutup:\n  1\n")
        self.assertEqual(lengkap.periksa(m), [
            "a/b/Sewa: konsep tanpa label (KONSEP-1)",
            "a/b/Sewa: konsep tanpa arti (KONSEP-1)",
            "a/b/Sewa: konsep tanpa termasuk (KONSEP-1)",
            "a/b/Sewa: konsep tanpa tidak_termasuk (KONSEP-1)",
            "a/b/n: ditulis dalam bentuk ringkas (TULIS-17)",
        ])


class KamusPertama(unittest.TestCase):
    def test_yang_termasuk_dari_dua_domain(self):  # KONSEP-2, dengan tata tulis kamus
        for m in modul_isi():
            for isi in m.isi.values():
                if not isinstance(isi, Konsep):
                    continue
                for bagian in ("termasuk", "tidak_termasuk"):
                    with self.subTest(konsep=isi.alamat, bagian=bagian):
                        domain = {teks.partition(":")[0] for kata, teks in isi.kartu
                                  if kata.partition(".")[0] == bagian}
                        self.assertGreaterEqual(len(domain), 2)

    def test_kasus_dua_domain_lulus(self):
        s = Susunan([m for t in SEMUA_ISI + [KAMUS_17] for m in baca(t, markdown=True)])
        hasil = {lap.contoh: lap.status for lap in jalankan(s)
                 if lap.contoh.startswith(("kemah-ceria/sewa/", "tunas-bangsa/spp/"))}
        self.assertEqual(len(hasil), 3)
        self.assertEqual(set(hasil.values()), {"lulus"})

    def test_pihak_lain_tidak_boleh_mewajibkan(self):  # KONSEP-8
        teks = KAMUS_17.replace("berlaku untuk Pembayaran:\n  sewa\n",
                                "berlaku untuk Pembayaran:\n  sewa         wajib\n")
        with self.assertRaisesRegex(KesalahanTulisan, "KONSEP-8"):
            Susunan([m for t in SEMUA_ISI + [teks] for m in baca(t, markdown=True)])


if __name__ == "__main__":
    unittest.main()
