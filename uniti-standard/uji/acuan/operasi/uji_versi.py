"""Uji untuk pembanding versi (07 §2.2, 08 §2.7) dan jembatan (05 §2.5).

Kasusnya di kasus/15-perubahan.md dan kasus/16-hubungan.md. Di sini
diperiksa hasil pembandingannya, dan keadaan yang wajib ditolak.
"""

import re
import unittest
from pathlib import Path

from program.baca import baca
from program.contoh import jalankan
from program.nilai import KesalahanTulisan
from program.susunan import Susunan
from program.versi import bandingkan

ACUAN = Path(__file__).parent.parent
# Isi (pustaka hitung, daftar kode, kamus) selalu terbaca.
ISI = [p.read_text(encoding="utf-8") for p in sorted((ACUAN.parents[1] / "isi").rglob("*.md"))]
PERUBAHAN = (ACUAN / "kasus" / "15-perubahan.md").read_text(encoding="utf-8")
HUBUNGAN = (ACUAN / "kasus" / "16-hubungan.md").read_text(encoding="utf-8")


def susun(*teks):
    return Susunan([m for t in ISI + list(teks) for m in baca(t, markdown=True)])


def banding(teks, lama, baru):
    s = susun(teks)
    modul = {m.nama_lengkap: m for m in s.semua_modul()}
    return bandingkan(s, modul[lama], modul[baru])


def status(teks):
    return {(lap.contoh, lap.versi): lap.status for lap in jalankan(susun(teks))}


def modul_saja(teks, alamat):
    """Satu modul dari tulisan, sampai modul berikutnya."""
    awal = teks.index(f"modul {alamat}\n")
    akhir = teks.find("\nmodul ", awal + 1)
    tutup = teks.find("\n```", awal)
    akhir = min(x for x in (akhir, tutup) if x != -1)
    return teks[awal:akhir]


class JenisPerubahan(unittest.TestCase):
    def test_sifat_baru_satu_tambah(self):  # U1, 07 §4
        h = banding(PERUBAHAN, "rudi/penyewaan@v1", "rudi/penyewaan@v2")
        self.assertEqual(h.tambah, ["rudi/penyewaan/kembali_dijanjikan"])
        self.assertEqual((h.ubah, h.hilang, h.arti_berubah, h.jadi_wajib, h.pakai),
                         ([], [], [], [], []))

    def test_pemakai_pindah_versi(self):  # U2
        h = banding(PERUBAHAN, "kemah-ceria/toko@v1", "kemah-ceria/toko@v2")
        self.assertEqual(h.tambah, ["kemah-ceria/toko/janji_kembali_sewa_lama"])
        self.assertEqual(h.pakai, ["rudi/penyewaan: v1 → v2"])

    def test_pemakai_terikat_versi_persis(self):  # UBAH-14, 15
        s = susun(PERUBAHAN)
        modul = {m.nama_lengkap: m for m in s.semua_modul()}
        self.assertIn(modul["rudi/penyewaan@v1"], s.terpasang(modul["kemah-ceria/toko@v1"]))
        self.assertNotIn(modul["rudi/penyewaan@v2"], s.terpasang(modul["kemah-ceria/toko@v1"]))

    def test_perilaku_berubah(self):  # U3, BUKTI-22
        h = banding(PERUBAHAN, "uniti/penyusutan@v3", "uniti/penyusutan@v4")
        self.assertEqual(h.tambah, ["uniti/penyusutan/akumulasi_maret_sisa_di_awal"])
        self.assertEqual(h.ubah, ["uniti/penyusutan/penyusutan", "uniti/penyusutan/akumulasi_maret"])
        self.assertEqual(len(h.perilaku_berubah), 1)
        p = h.perilaku_berubah[0]
        self.assertEqual((p.contoh, p.lama, p.baru),
                         ("uniti/penyusutan/akumulasi_maret", "999.999 IDR", "1.000.011 IDR"))
        self.assertIn("kebijakan baru", p.alasan)

    def test_contoh_yang_hilang(self):  # UBAH-6, BUKTI-21
        awal = PERUBAHAN.index("contoh penyusutan_februari", PERUBAHAN.index("modul uniti/penyusutan@v4"))
        akhir = PERUBAHAN.index("contoh akumulasi_maret_sisa_di_awal")
        teks = PERUBAHAN[:awal] + PERUBAHAN[akhir:]
        h = banding(teks, "uniti/penyusutan@v3", "uniti/penyusutan@v4")
        self.assertEqual(h.hilang, ["uniti/penyusutan/penyusutan_februari"])

    def test_gagal_tanpa_ditandai_menghalangi_pembekuan(self):  # 08 §2.6
        v4 = PERUBAHAN.index("modul uniti/penyusutan@v4")
        bagian = PERUBAHAN[v4:]
        for baris in ("  status       diganti\n",
                      "  alasan       Mengikuti kebijakan baru: sisa ke bulan pertama.\n",
                      "  pengganti    akumulasi_maret_sisa_di_awal\n"):
            bagian = bagian.replace(baris, "", 1)
        hasil = status(PERUBAHAN[:v4] + bagian)
        self.assertEqual(hasil[("uniti/penyusutan/akumulasi_maret", "v4")], "gagal")

    def test_versi_melompat(self):  # UBAH-2
        teks = PERUBAHAN.replace("modul rudi/penyewaan@v2", "modul rudi/penyewaan@v3")
        with self.assertRaisesRegex(KesalahanTulisan, "UBAH-2"):
            banding(teks.replace("pakai rudi/penyewaan@v2", "pakai rudi/penyewaan@v3"),
                    "rudi/penyewaan@v1", "rudi/penyewaan@v3")

    def test_arti_berubah(self):  # UBAH-7, 04 §2.9
        lama = modul_saja(PERUBAHAN, "rudi/penyewaan@v1")
        baru = (lama.replace("@v1", "@v2")
                .replace("sifat mulai : tanggal", "sifat mulai : saat"))
        teks = "```uniti\n" + lama + "\n" + baru + "\n```\n"
        h = banding(teks, "rudi/penyewaan@v1", "rudi/penyewaan@v2")
        self.assertEqual(h.arti_berubah, ["rudi/penyewaan/mulai"])

    def test_menjadi_wajib(self):  # 04 §2.9
        lama = modul_saja(PERUBAHAN, "rudi/penyewaan@v1")
        lama = re.sub(r"\ncontoh .*", "", lama, flags=re.DOTALL)
        baru = (lama.replace("@v1", "@v2")
                .replace("  selesai      wajib\n", "  selesai      wajib\n  tarif_harian wajib\n"))
        teks = "```uniti\n" + lama + "\n" + baru + "\n```\n"
        h = banding(teks, "rudi/penyewaan@v1", "rudi/penyewaan@v2")
        self.assertEqual(h.jadi_wajib, ["tarif_harian untuk Sewa"])
        self.assertEqual(h.ubah, ["rudi/penyewaan/berlaku untuk Sewa: tarif_harian"])


class Jembatan(unittest.TestCase):
    def test_contoh_gabungan_lulus(self):  # U4
        self.assertEqual(set(status(HUBUNGAN).values()), {"lulus"})

    def test_jembatan_terbaca_di_kartu(self):
        s = susun(HUBUNGAN)
        kasir = next(m for m in s.semua_modul() if m.alamat == "klinik-sehat/kasir")
        self.assertEqual(kasir.isi["bpjs"].jembatan, [("sama_persis", "apotek-ria/kasir/bpjs")])

    def test_jembatan_ke_standar_luar(self):  # HUBUNGAN-8
        teks = "modul contoh/a@v1\n\nkonsep Kelas\n  mirip        https://schema.org/Course\n"
        self.assertEqual(baca(teks)[0].isi["Kelas"].jembatan, [("mirip", "https://schema.org/Course")])

    def test_jembatan_tanpa_alamat_lengkap(self):  # HUBUNGAN-8
        teks = "modul contoh/a@v1\n\nkonsep Kelas\n  mirip        Course\n"
        with self.assertRaisesRegex(KesalahanTulisan, "HUBUNGAN-8"):
            baca(teks)

    def test_jembatan_beda_macam(self):  # HUBUNGAN-12
        teks = HUBUNGAN.replace("sama_persis  apotek-ria/kasir/bpjs",
                                "sama_persis  uniti/pembayaran/Pembayaran")
        with self.assertRaisesRegex(KesalahanTulisan, "HUBUNGAN-12"):
            susun(teks)

    def test_pilihan_modul_yang_tidak_dipasang(self):  # HUBUNGAN-5
        teks = HUBUNGAN.replace("modul klinik-sehat/laporan@v1\n  pakai uniti/pembayaran@v0\n"
                                "  pakai klinik-sehat/kasir@v1\n  pakai apotek-ria/kasir@v1\n",
                                "modul klinik-sehat/laporan@v1\n  pakai uniti/pembayaran@v0\n"
                                "  pakai klinik-sehat/kasir@v1\n")
        hasil = status(teks)
        self.assertEqual(hasil[("klinik-sehat/laporan/bpjs_gabungan_oktober", "v1")],
                         "kesalahan tulisan")


if __name__ == "__main__":
    unittest.main()
