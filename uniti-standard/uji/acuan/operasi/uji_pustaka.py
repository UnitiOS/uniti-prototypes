"""Uji untuk pustaka hitung yang pertama (06 §2.5, keputusan 0045).

Cara hitung yang dulu menjadi operasi kini bantu di `pustaka/hitung.md`.
Uji di sini adalah uji operasi lama, dengan angka yang sama, dijalankan
lewat bantu itu. Yang berubah hanya macam alasan untuk kegagalan yang
diperiksa pustaka sendiri: *dinyatakan aturan*.
"""

import datetime as dt
import unittest
from pathlib import Path

from program import operasi as op
from program.contoh import baca_berkas
from program.hitung import JENIS, Aksi, Fakta, Gudang, Penilai
from program.nilai import (
    KOSONG, UTC, Hal, KesalahanTulisan, Kumpulan, Pilihan, Rekaman, TidakDapatDihitung,
    angka, satuan, waktu, zona,
)

PUSTAKA = Path(__file__).parent.parent / "pustaka" / "hitung.md"
WIB = zona("WIB")
T = dt.date(2026, 10, 1)


def a(teks):
    return angka(teks)


def k(*anggota, berurutan=True):
    return Kumpulan(tuple(anggota), berurutan)


def angka_angka(*teks, berurutan=False):
    return k(*(a(x) for x in teks), berurutan=berurutan)


def pilihan(nama):
    return Pilihan(f"uniti/hitung/{nama}")


def daftar(bobot, anggota=None, berurutan=True):
    """Kumpulan rekaman {anggota, bobot} untuk `bagi_habis`."""
    anggota = anggota or [Hal(f"h{i}") for i in range(len(bobot))]
    return k(*(Rekaman({"anggota": h, "bobot": a(w)}) for h, w in zip(anggota, bobot)),
             berurutan=berurutan)


class DasarPustaka(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        susunan = baca_berkas(PUSTAKA)
        cls.modul = next(m for m in susunan.semua_modul() if m.alamat == "uniti/hitung")
        D = dt.datetime(2026, 10, 1, tzinfo=UTC)
        aksi = Aksi(D, Hal("pelaku"))
        # Pemecah seri: r2 berlaku lebih dulu dari r1, r1 lebih dulu dari r3.
        cls.ruang = [Hal("r1"), Hal("r2"), Hal("r3")]
        berlaku = [dt.date(2026, 9, 2), dt.date(2026, 9, 1), dt.date(2026, 9, 3)]
        fakta = [Fakta(h, JENIS, "x", b, D, aksi, urutan=i)
                 for i, (h, b) in enumerate(zip(cls.ruang, berlaku))]
        cls.penilai = Penilai(susunan, [cls.modul], Gudang(fakta), D)

    def bantu(self, nama, *args):
        return self.penilai.hitung(self.modul.isi[nama], None, list(args), T)

    def bagian(self, *args):
        return [r.baca("bagian") for r in self.bantu("bagi_habis", *args).anggota]

    def assertDinyatakan(self, nama, *args):
        """Kegagalan yang diperiksa pustaka sendiri (keputusan 0045 nomor 7)."""
        with self.assertRaises(TidakDapatDihitung) as cm:
            self.bantu(nama, *args)
        self.assertEqual(cm.exception.macam, "dinyatakan aturan")


class Bulatkan(DasarPustaka):
    """Uji kertas E3, G3, X1; dulu HITUNG-22."""

    def bulatkan(self, n, ke, cara):
        return self.bantu("bulatkan", n, ke, pilihan(cara))

    def test_biasa_setengah_menjauhi_nol(self):
        self.assertEqual(self.bulatkan(a("0,125"), a("0,01"), "biasa"), a("0,13"))
        self.assertEqual(self.bulatkan(a("−0,125"), a("0,01"), "biasa"), a("−0,13"))
        self.assertEqual(self.bulatkan(a("0,124"), a("0,01"), "biasa"), a("0,12"))

    def test_kehadiran_e3(self):
        persen = op.kali(op.bagi(a("90"), a("96")), a("100"))
        self.assertEqual(self.bulatkan(persen, a("0,1"), "biasa"), a("93,8"))

    def test_gaji_prorata_g3(self):
        lama_bulan = a("31")
        bagian = op.tambah(
            op.bagi(op.kali(a("9.000.000 IDR"), a("15")), lama_bulan),
            op.bagi(op.kali(a("9.300.000 IDR"), a("16")), lama_bulan), WIB)
        self.assertEqual(self.bulatkan(bagian, a("1 IDR"), "biasa"), a("9.154.839 IDR"))

    def test_ke_atas_x1(self):
        self.assertEqual(self.bulatkan(a("4,8 kg"), a("0,5 kg"), "ke_atas"), a("5 kg"))
        self.assertEqual(self.bulatkan(a("4,8 kg"), a("0,5 kg"), "ke_bawah"), a("4,5 kg"))

    def test_negatif(self):
        """ke_atas ke yang lebih besar, ke_bawah ke yang lebih kecil."""
        self.assertEqual(self.bulatkan(a("−4,8 kg"), a("0,5 kg"), "ke_atas"), a("−4,5 kg"))
        self.assertEqual(self.bulatkan(a("−4,8 kg"), a("0,5 kg"), "ke_bawah"), a("−5 kg"))

    def test_satuan_kelipatan_harus_sama(self):
        with self.assertRaises(TidakDapatDihitung) as cm:
            self.bulatkan(a("4,8 kg"), a("1 IDR"), "biasa")
        self.assertEqual(cm.exception.macam, "satuan tidak cocok")


class BagiHabis(DasarPustaka):
    """Uji kertas K4, K5, K6; dulu HITUNG-23."""

    def test_luas_k5(self):
        self.assertEqual(
            self.bagian(a("10.000.000 IDR"), daftar(["120 m²", "80 m²", "100 m²"]),
                        a("1 IDR"), pilihan("pecahan_terbesar")),
            [a("4.000.000 IDR"), a("2.666.667 IDR"), a("3.333.333 IDR")])

    def test_seri_dipecah_menurut_urutan(self):
        """Batas yang belum teruji di K5: dua pecahan yang sama."""
        self.assertEqual(self.bagian(a("100 IDR"), daftar(["1", "1", "1"]), a("1 IDR"),
                                     pilihan("pecahan_terbesar")),
                         [a("34 IDR"), a("33 IDR"), a("33 IDR")])

    def test_penyusutan_k4(self):
        bagian = self.bagian(a("12.000.000 IDR"), daftar(["1"] * 36), a("1 IDR"),
                             pilihan("ke_akhir"))
        self.assertEqual(bagian[:35], [a("333.333 IDR")] * 35)
        self.assertEqual(bagian[35], a("333.345 IDR"))
        self.assertEqual(op.jumlah(bagian[:3]), a("999.999 IDR"))

    def test_pendapatan_k6(self):
        bagian = self.bagian(a("10.000.000 IDR"), daftar(["1"] * 12), a("1 IDR"),
                             pilihan("ke_akhir"))
        self.assertEqual(bagian[0], a("833.333 IDR"))
        self.assertEqual(bagian[-1], a("833.337 IDR"))
        self.assertEqual(op.jumlah(bagian[:5]), a("4.166.665 IDR"))

    def test_ke_awal_dan_total_negatif(self):
        self.assertEqual(self.bagian(a("−10 IDR"), daftar(["1", "1", "1"]), a("1 IDR"),
                                     pilihan("ke_awal")),
                         [a("−4 IDR"), a("−3 IDR"), a("−3 IDR")])

    def test_jumlah_selalu_tepat(self):
        for sisa in ("pecahan_terbesar", "ke_awal", "ke_akhir"):
            bagian = self.bagian(a("1.000.000 IDR"), daftar(["3", "7", "11", "13"]),
                                 a("1 IDR"), pilihan(sisa))
            self.assertEqual(op.jumlah(bagian), a("1.000.000 IDR"), sisa)

    def test_bobot_tidak_sah(self):
        """Dulu macam alasan "bobot tidak sah", yang dihapus di 0045."""
        for bobot in (["1", "−1"], ["0", "0"], []):
            self.assertDinyatakan("bagi_habis", a("10 IDR"), daftar(bobot), a("1 IDR"),
                                  pilihan("pecahan_terbesar"))

    def test_total_bukan_kelipatan(self):
        self.assertDinyatakan("bagi_habis", a("10,5 IDR"), daftar(["1", "1"]), a("1 IDR"),
                              pilihan("pecahan_terbesar"))

    def test_urutan_ditulis_pemakai(self):
        """Kumpulan yang tidak berurutan diurutkan dulu dengan
        `menurut_anggota`, menurut pemecah seri anggotanya: r2, r1, r3."""
        r1, r2, r3 = self.ruang
        acak = daftar(["1", "1", "1"], [r1, r2, r3], berurutan=False)
        with self.assertRaises(KesalahanTulisan):  # HITUNG-18
            self.bantu("bagi_habis", a("100 IDR"), acak, a("1 IDR"), pilihan("pecahan_terbesar"))
        urut = self.bantu("menurut_anggota", acak)
        hasil = self.bantu("bagi_habis", a("100 IDR"), urut, a("1 IDR"),
                           pilihan("pecahan_terbesar"))
        self.assertEqual([(r.baca("anggota"), r.baca("bagian")) for r in hasil.anggota],
                         [(r2, a("34 IDR")), (r1, a("33 IDR")), (r3, a("33 IDR"))])


class Ringkas(DasarPustaka):
    """Uji kertas C2."""

    TUNGGU = ["10 menit", "25 menit", "15 menit", "40 menit", "20 menit"]

    def test_rata_dan_median_c2(self):
        tunggu = angka_angka(*self.TUNGGU)
        self.assertEqual(self.bantu("rata", tunggu), a("22 menit"))
        self.assertEqual(self.bantu("median", tunggu), a("20 menit"))

    def test_median_genap(self):
        """Batas yang belum teruji di C2: banyak data genap."""
        self.assertEqual(self.bantu("median", angka_angka(*self.TUNGGU, "30 menit")),
                         a("22,5 menit"))

    def test_nilai_kembar(self):
        """Dua angka 7 dari kumpulan yang tidak berurutan (keputusan 0045)."""
        self.assertEqual(self.bantu("median", angka_angka("7", "3", "7", "5")), a("6"))

    def test_persentil_peringkat_terdekat(self):
        nilai = angka_angka("5", "1", "4", "2", "3", "10", "9", "8", "7", "6")
        self.assertEqual(self.bantu("persentil", nilai, a("0,9")), a("9"))
        self.assertEqual(self.bantu("persentil", nilai, a("0,91")), a("10"))
        self.assertEqual(self.bantu("persentil", nilai, a("1")), a("10"))
        for p in ("0", "1,1", "−0,5"):
            self.assertDinyatakan("persentil", nilai, a(p))

    def test_kumpulan_kosong(self):
        for nama in ("rata", "median"):
            self.assertDinyatakan(nama, k(berurutan=False))
        self.assertDinyatakan("persentil", k(berurutan=False), a("0,5"))

    def test_median_hanya_angka(self):
        tanggal = [waktu("1 Okt 2026", WIB), waktu("3 Okt 2026", WIB)]
        for n in (1, 2):
            with self.assertRaises(KesalahanTulisan):
                self.bantu("median", k(*tanggal[:n], berurutan=False))


class UbahUang(DasarPustaka):
    """Uji kertas K2. Kurs hanya dibaca bila mata uangnya berbeda."""

    IDR = op.satuan_sebagai_pilihan(satuan("IDR"))

    def test_mata_uang_sama_tanpa_kurs(self):
        self.assertEqual(self.bantu("ubah_uang", a("1.000.000 IDR"), self.IDR, KOSONG),
                         a("1.000.000 IDR"))

    def test_kurs(self):
        self.assertEqual(self.bantu("ubah_uang", a("100 USD"), self.IDR, a("16.200 IDR/USD")),
                         a("1.620.000 IDR"))
        with self.assertRaises(TidakDapatDihitung) as cm:
            self.bantu("ubah_uang", a("100 USD"), self.IDR, KOSONG)
        self.assertEqual(cm.exception.macam, "nilai kosong")

    def test_kurs_tanpa_satuan(self):
        """100 USD × 16.200 adalah 1.620.000 USD, bukan rupiah."""
        self.assertDinyatakan("ubah_uang", a("100 USD"), self.IDR, a("16.200"))


if __name__ == "__main__":
    unittest.main()
