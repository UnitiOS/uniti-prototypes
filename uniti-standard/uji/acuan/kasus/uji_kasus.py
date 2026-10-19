"""Menjalankan setiap contoh di berkas-berkas kasus.

Setiap contoh wajib lulus. Supaya lulus itu bermakna, setiap contoh juga
dijalankan dengan hasil yang sengaja diubah, dan wajib gagal.
"""

import re
import unittest
from pathlib import Path

from program.baca import baca
from program.contoh import jalankan
from program.susunan import Susunan

FOLDER = Path(__file__).parent
BERKAS = sorted(FOLDER.glob("*.md"))

# Hasil pengganti yang pasti salah, menurut bentuk hasil aslinya.
_SALAH = [
    (re.compile(r"^diterima$"), "ditolak oleh KONSEP-6"),
    (re.compile(r"^ditolak oleh "), "diterima"),
    (re.compile(r"^tidak dapat dihitung: "), "kosong"),
    (re.compile(r"^kosong$"), "tidak dapat dihitung: bagi nol"),
    (re.compile(r".*"), "123.456.789 IDR"),
]

_HASIL = re.compile(r"^(  hasil +)(.*)$", re.MULTILINE)


def laporan(teks):
    return {lap.contoh: lap for lap in jalankan(Susunan(baca(teks, markdown=True)))}


class Kasus(unittest.TestCase):
    def test_ada_berkas(self):
        self.assertTrue(BERKAS)

    def test_semua_contoh_lulus(self):
        for berkas in BERKAS:
            for alamat, lap in laporan(berkas.read_text(encoding="utf-8")).items():
                with self.subTest(contoh=alamat):
                    self.assertIn(lap.status, ("lulus", "diganti"), lap.keterangan)

    def test_hasil_yang_diubah_membuat_contoh_gagal(self):
        for berkas in BERKAS:
            teks = berkas.read_text(encoding="utf-8")
            asli = laporan(teks)
            for m in _HASIL.finditer(teks):
                salah = next(ganti for pola, ganti in _SALAH if pola.match(m.group(2)))
                ubah = teks[:m.start(2)] + salah + teks[m.end(2):]
                beda = [(alamat, lap.status) for alamat, lap in laporan(ubah).items()
                        if lap.status != asli[alamat].status]
                with self.subTest(berkas=berkas.name, baris=teks.count("\n", 0, m.start()) + 1):
                    self.assertEqual(len(beda), 1, beda)
                    self.assertEqual(beda[0][1], "gagal", beda)


if __name__ == "__main__":
    unittest.main()
