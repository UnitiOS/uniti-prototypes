"""Menjalankan setiap contoh di berkas-berkas kasus dan pustaka hitung.

Setiap contoh wajib lulus. Supaya lulus itu bermakna, setiap contoh juga
dijalankan dengan hasil yang sengaja diubah, dan wajib gagal. Modul pustaka
isi (pustaka hitung dan daftar kode) selalu tersedia, sehingga kasus bisa
memakainya.
"""

import re
import unittest
from pathlib import Path

from program.baca import baca
from program.contoh import jalankan
from program.susunan import Susunan

FOLDER = Path(__file__).parent
ISI = FOLDER.parents[2] / "isi"
PUSTAKA = sorted(ISI.rglob("*.md"))
BERKAS = sorted(FOLDER.glob("*.md")) + PUSTAKA

# Hasil pengganti yang pasti salah, menurut bentuk hasil aslinya.
_SALAH = [
    (re.compile(r"^diterima$"), "ditolak oleh KONSEP-6"),
    (re.compile(r"^ditolak oleh "), "diterima"),
    (re.compile(r"^tidak dapat dihitung: "), "kosong"),
    (re.compile(r"^kosong$"), "tidak dapat dihitung: bagi nol"),
    (re.compile(r".*"), "123.456.789 IDR"),
]

_HASIL = re.compile(r"^(  hasil +)(.*)$", re.MULTILINE)


def laporan(teks, berkas):
    """Laporan contoh di `teks` saja, dengan modul pustaka yang lain ikut
    terbaca."""
    sendiri = baca(teks, markdown=True)
    lain = [m for p in PUSTAKA if p != berkas
            for m in baca(p.read_text(encoding="utf-8"), markdown=True)]
    alamat = {m.alamat for m in sendiri}
    return {(lap.contoh, lap.versi): lap for lap in jalankan(Susunan(sendiri + lain))
            if lap.contoh.rpartition("/")[0] in alamat}


def _diganti(teks, posisi, asli):
    """Hasil di contoh yang diganti tidak dijalankan lagi (BUKTI-21), jadi
    mengubahnya tidak membuat contoh itu gagal."""
    nama = re.findall(r"^contoh (\S+)$", teks[:posisi], re.MULTILINE)[-1]
    alamat, versi = re.findall(r"^modul (\S+)@(\S+)$", teks[:posisi], re.MULTILINE)[-1]
    lap = asli.get((f"{alamat}/{nama}", versi))
    return lap is not None and lap.status == "diganti"


class Kasus(unittest.TestCase):
    def test_ada_berkas(self):
        self.assertTrue(BERKAS)

    def test_semua_contoh_lulus(self):
        for berkas in BERKAS:
            for alamat, lap in laporan(berkas.read_text(encoding="utf-8"), berkas).items():
                with self.subTest(contoh=alamat):
                    self.assertIn(lap.status, ("lulus", "diganti"), lap.keterangan)

    def test_hasil_yang_diubah_membuat_contoh_gagal(self):
        for berkas in BERKAS:
            teks = berkas.read_text(encoding="utf-8")
            asli = laporan(teks, berkas)
            for m in _HASIL.finditer(teks):
                if _diganti(teks, m.start(), asli):
                    continue
                salah = next(ganti for pola, ganti in _SALAH if pola.match(m.group(2)))
                ubah = teks[:m.start(2)] + salah + teks[m.end(2):]
                beda = [(alamat, lap.status) for alamat, lap in laporan(ubah, berkas).items()
                        if lap.status != asli[alamat].status]
                with self.subTest(berkas=berkas.name, baris=teks.count("\n", 0, m.start()) + 1):
                    self.assertEqual(len(beda), 1, beda)
                    self.assertEqual(beda[0][1], "gagal", beda)


if __name__ == "__main__":
    unittest.main()
