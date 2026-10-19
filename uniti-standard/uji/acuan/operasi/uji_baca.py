"""Uji untuk pembaca notasi acuan: lampiran A §2.6, §2.7, §4, dan §5."""

import unittest

from program.baca import (
    Baris, KesalahanTulisan, Misalkan, Panggil, SatuanTulis, baca, tulis, urai,
    urai_teks,
)
from program.nilai import angka, satuan, zona


def kurung(teks):
    return tulis(urai_teks(teks))


def baris(*isi):
    return [Baris(i + 1, 2, x) for i, x in enumerate(isi)]


class UrutanBaca(unittest.TestCase):
    """Tabel urutan baca di lampiran A §4, TULIS-12."""

    def test_tabel_lampiran(self):
        self.assertEqual(kurung("a + b × c"), "(a + (b × c))")
        self.assertEqual(kurung("− jumlah(k) + 5"), "((− jumlah(k)) + 5)")
        self.assertEqual(kurung("bukan ada(x) atau x = 0"), "((bukan ada(x)) atau (x = 0))")
        self.assertEqual(kurung("x dengan jumlah = x.jumlah × n"),
                         "(x dengan jumlah = (x.jumlah × n))")
        self.assertEqual(kurung("s.barang = ini dan T dalam s.masa"),
                         "((s.barang = ini) dan (T dalam s.masa))")

    def test_bukan_lebih_longgar_dari_perbandingan(self):
        self.assertEqual(kurung("bukan a = b"), "(bukan (a = b))")

    def test_dengan_dua_kali(self):
        self.assertEqual(kurung("r dengan a = 1 dengan b = 2"),
                         "((r dengan a = 1) dengan b = 2)")

    def test_jika_meluas_sejauh_mungkin(self):
        self.assertEqual(kurung("jika a maka 1 selain itu 2 + 3"),
                         "(jika a maka 1 selain itu (2 + 3))")
        self.assertEqual(kurung("terbesar(0, (jika ada(b) maka b selain itu a) − c)"),
                         "terbesar(0, ((jika ada(b) maka b selain itu a) − c))")

    def test_kata_kunci_sesudah_titik_dan_di_rekaman(self):
        self.assertEqual(kurung("{klaim: k, jumlah: b}.jumlah"), "{klaim: k, jumlah: b}.jumlah")


class NilaiTetap(unittest.TestCase):
    """Lampiran A §2.3, TULIS-5 sampai TULIS-7."""

    def test_angka_bersatuan_dan_koma(self):
        n = urai_teks("terkecil(1, 5)")
        self.assertEqual(len(n.biasa), 2)
        n = urai_teks("terkecil(1,5)")
        self.assertEqual(len(n.biasa), 1)
        self.assertEqual(n.biasa[0].nilai, angka("1,5"))
        self.assertEqual(urai_teks("50.000 IDR/hari").nilai, angka("50.000 IDR/hari"))

    def test_nama_sesudah_angka_bukan_satuan_bila_kata_kunci(self):
        self.assertEqual(kurung("jika a maka 5 selain itu 0"), "(jika a maka 5 selain itu 0)")

    def test_saat_di_aturan_wajib_berzona(self):
        urai_teks("6 Okt 2026 09.00 WIB")
        with self.assertRaises(KesalahanTulisan):
            urai_teks("6 Okt 2026 09.00")
        self.assertEqual(urai_teks("6 Okt 2026 09.00", zona("WIB")).nilai.utcoffset().seconds,
                         7 * 3600)

    def test_teks_dengan_petik(self):
        self.assertEqual(urai_teks('"Tenda ""dome"""@id').nilai.isi, 'Tenda "dome"')


class Panggilan(unittest.TestCase):
    """Lampiran A §2.7, TULIS-15."""

    def test_tempat_satuan(self):
        n = urai_teks("lama(bulan, hari)")
        self.assertEqual(tulis(n.biasa[0]), "bulan")
        self.assertEqual(n.biasa[1], SatuanTulis(satuan("hari")))
        self.assertEqual(urai_teks("ubah(n, ke: IDR)").arg("ke"), SatuanTulis(satuan("IDR")))

    def test_cara_boleh_kata_kunci(self):
        n = urai_teks("bagi_habis(t, k, bobot: x: x.luas, ke: 1 IDR, sisa: terbesar)")
        self.assertEqual(n.arg("sisa").nama, "terbesar")

    def test_pengikat_dan_argumen_bernama(self):
        n = urai_teks("persentil(k, x: x.lama, 0,9)")
        self.assertEqual([type(a).__name__ for a in n.biasa], ["Nama", "Pengikat", "Tetap"])
        n = urai_teks("lipat(k, awal: 0, langkah: (s, x): s + x)")
        self.assertEqual(n.arg("langkah").nama, ("s", "x"))

    def test_bentuk_yang_salah(self):
        for teks in ("bulatkan(n, cara: biasa, ke: 1 IDR)",   # urutan bernama
                     "bulatkan(n, ke: 1 IDR)",                # cara wajib
                     "satu(a, b)",
                     "semua_benar(k)",
                     "riwayat(r, dalam: m)",                  # bukan x.s
                     "jumlah(ke: 1, k)"):
            with self.assertRaises(KesalahanTulisan, msg=teks):
                urai_teks(teks)

    def test_p_persentil_wajib_tetap(self):
        """HITUNG-50."""
        urai_teks("persentil(k, 1)")
        for teks in ("persentil(k, p)", "persentil(k, 0)", "persentil(k, 1,1)",
                     "persentil(k, 0,5 IDR)", "persentil(k, x: x.lama, 0,5 + 0,4)"):
            with self.assertRaises(KesalahanTulisan, msg=teks):
                urai_teks(teks)


class Misalkan_(unittest.TestCase):
    """Lampiran A §2.6, TULIS-14."""

    def test_baris_baris(self):
        n = urai(baris("misalkan pkp = ini.penghasilan_kena_pajak",
                       "misalkan batas = 60.000.000 IDR",
                       "terkecil(pkp, batas) × 5%"))
        self.assertIsInstance(n, Misalkan)
        self.assertEqual(tulis(n.tubuh.tubuh), "(terkecil(pkp, batas) × 0,05)")

    def test_kurung_terbuka_melanjutkan_baris(self):
        n = urai(baris("misalkan a = terkecil(1,", "  2)", "a"))
        self.assertEqual(tulis(n), "(misalkan a = terkecil(1, 2); a)")

    def test_misalkan_di_dalam_pengikat(self):
        n = urai(baris("lipat(k, awal: 0,", "  langkah: (s, x):",
                       "    misalkan b = s + x", "    b × 2", ")"))
        self.assertIsInstance(n.arg("langkah").tubuh, Misalkan)

    def test_pindah_baris_di_luar_misalkan_sama_dengan_spasi(self):
        self.assertEqual(tulis(urai(baris("a +", "b"))), "(a + b)")


class BukanContoh(unittest.TestCase):
    """Lampiran A §5."""

    def test_semua_ditolak(self):
        for isi in (["1.5"], ["harga - diskon"], ["harga * 2"], ["jika a maka b"],
                    ["0 < x < 10"], ["misalkan x = 1, x + 1"],
                    ["bagi_habis(t, k, bobot: 1, ke: 1 IDR, sisa: terbesar)"],
                    ["misalkan jumlah = 1", "jumlah"], ["pada(6 Okt, x)"],
                    ["x + misalkan y = 1", "y"]):
            with self.assertRaises(KesalahanTulisan, msg=isi):
                urai(baris(*isi))


class Bagian(unittest.TestCase):
    """Lampiran A §2.8 dan §2.10."""

    def test_markdown_hanya_blok_uniti(self):
        teks = "# Judul\n\n```\nkonsep Bukan\n```\n\n```uniti\nmodul a/b@v1\n\nkonsep Ya\n```\n"
        (m,) = baca(teks, markdown=True)
        self.assertEqual(list(m.isi), ["Ya"])

    def test_tulisan_dimulai_dengan_modul(self):
        with self.assertRaises(KesalahanTulisan):
            baca("konsep Sewa\n")

    def test_bentuk_ringkas_dan_lengkap_sama(self):
        ringkas, = baca("modul a/b@v1\n\nbantu Sewa.masa : rentang:\n  rentang(ini.mulai, ini.selesai)\n")
        lengkap, = baca("modul a/b@v1\n\nbantu Sewa.masa : rentang\n  label.id  Masa\n"
                        "  aturan:\n    rentang(ini.mulai, ini.selesai)\n")
        self.assertEqual(ringkas.isi["masa"].ungkapan, lengkap.isi["masa"].ungkapan)

    def test_hitungan_wajib_terbuka_atau_tertutup(self):
        with self.assertRaises(KesalahanTulisan):
            baca("modul a/b@v1\n\nhitungan Sewa.total : angka (uang, bertambah):\n  1\n")


if __name__ == "__main__":
    unittest.main()
