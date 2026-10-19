"""Uji untuk nilai: tata tulis angka, satuan, waktu, dan macam alasan."""

import datetime as dt
import unittest
from fractions import Fraction

from program.nilai import (
    Angka, KesalahanTulisan, Satuan, TidakDapatDihitung, angka, berujung,
    bilangan, satuan, tulis_bilangan, waktu, zona,
)


class Bilangan(unittest.TestCase):
    """Lampiran A §2.3, TULIS-5."""

    def test_titik_ribuan_dan_koma_desimal(self):
        self.assertEqual(bilangan("1.234,5"), Fraction(2469, 2))
        self.assertEqual(bilangan("150000"), 150000)
        self.assertEqual(bilangan("0,8"), Fraction(4, 5))

    def test_persen_dibagi_seratus(self):
        self.assertEqual(bilangan("5%"), Fraction(1, 20))
        self.assertEqual(bilangan("93,75%"), Fraction(15, 16))

    def test_negatif_dengan_tanda_kurang(self):
        self.assertEqual(bilangan("−5.000"), -5000)

    def test_bukan_contoh(self):
        for teks in ("1.5", "1.50.000", "-5", "1,"):
            with self.assertRaises(KesalahanTulisan, msg=teks):
                bilangan(teks)

    def test_tulis_kembali(self):
        self.assertEqual(tulis_bilangan(Fraction(-24691, 20)), "−1.234,55")
        self.assertEqual(tulis_bilangan(Fraction(1, 3)), "1/3")


class SatuanDanAngka(unittest.TestCase):
    """Lampiran A §2.4; 06 §2.8."""

    def test_satuan_majemuk(self):
        self.assertEqual(satuan("IDR/hari"), Satuan((("IDR", 1), ("hari", -1))))
        self.assertEqual(satuan("cm³/kg"), Satuan((("cm", 3), ("kg", -1))))
        self.assertEqual(str(satuan("IDR/hari")), "IDR/hari")

    def test_dibaca_dari_kiri(self):
        self.assertEqual(satuan("kg/m·jam"), Satuan.dari({"kg": 1, "m": -1, "jam": 1}))

    def test_satuan_tidak_dikenal(self):
        with self.assertRaises(KesalahanTulisan):
            satuan("ons")

    def test_angka_bersatuan(self):
        self.assertEqual(angka("50.000 IDR/hari"),
                         Angka(50000, satuan("IDR/hari")))
        self.assertEqual(str(angka("2,5 kg")), "2,5 kg")


class Berujung(unittest.TestCase):
    """HITUNG-21."""

    def test_berujung(self):
        self.assertTrue(berujung(Fraction(1, 8)))
        self.assertTrue(berujung(Fraction(12000000, 36) * 36))
        self.assertFalse(berujung(Fraction(135000000, 31)))
        self.assertFalse(berujung(Fraction(1, 3)))


class Waktu(unittest.TestCase):
    """Lampiran A §2.3 dan §2.4, TULIS-6 dan TULIS-7."""

    def test_tanggal(self):
        self.assertEqual(waktu("6 Okt 2026"), dt.date(2026, 10, 6))
        self.assertEqual(waktu("6 Oktober 2026"), dt.date(2026, 10, 6))

    def test_tanggal_tanpa_tahun_ditolak(self):
        with self.assertRaises(KesalahanTulisan):
            waktu("6 Okt")

    def test_saat_dengan_zona(self):
        t = waktu("6 Okt 2026 09.00 WIB")
        self.assertEqual(t.astimezone(dt.timezone.utc).hour, 2)
        self.assertEqual(waktu("6 Okt 2026 09.00 UTC+5.30").utcoffset(),
                         dt.timedelta(hours=5, minutes=30))

    def test_saat_tanpa_zona_memakai_zona_baku_contoh(self):
        self.assertEqual(waktu("6 Okt 2026 12.00", zona("WITA")).utcoffset(),
                         dt.timedelta(hours=8))
        with self.assertRaises(KesalahanTulisan):
            waktu("6 Okt 2026 12.00")


class MacamAlasan(unittest.TestCase):
    """HITUNG-28: macam alasan dari daftar tertutup."""

    def test_daftar_tertutup(self):
        TidakDapatDihitung("bukan satu", "dua kurs")
        with self.assertRaises(ValueError):
            TidakDapatDihitung("data hilang", "bukan macam yang sah")


if __name__ == "__main__":
    unittest.main()
