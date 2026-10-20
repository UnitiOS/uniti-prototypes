"""Uji untuk operasi di 06-aturan-hitung §2.5 sampai §2.9.

Angka diambil dari uji kertas (uji/01-hitung.md) bila ada, ditambah titik
batas yang belum teruji menurut uji/periksa/01-hitung.md §5.
"""

import datetime as dt
import unittest
from fractions import Fraction

from program import operasi as op
from program.nilai import (
    KOSONG, Angka, BelumDiatur, Hal, KesalahanTulisan, Kumpulan, Pilihan,
    Rekaman, Rentang, TidakDapatDihitung, angka, satuan, waktu, zona,
)

WIB = zona("WIB")


def a(teks):
    return angka(teks)


def t(teks):
    return waktu(teks, WIB)


def k(*anggota, berurutan=True):
    return Kumpulan(tuple(anggota), berurutan)


class DasarUji(unittest.TestCase):
    def assertTidakDapatDihitung(self, macam, fungsi, *args):
        with self.assertRaises(TidakDapatDihitung) as cm:
            fungsi(*args)
        self.assertEqual(cm.exception.macam, macam)


class Hitung(DasarUji):
    """HITUNG-20 dan HITUNG-24; 06 §2.8."""

    def test_pecahan_pasti(self):
        sepertiga = op.bagi(a("1.000.000"), a("3"))
        self.assertEqual(sepertiga.nilai, Fraction(1000000, 3))
        self.assertEqual(op.kali(sepertiga, a("3")), a("1.000.000"))

    def test_satuan_ikut_dihitung(self):
        masa = op.rentang(t("6 Okt 2026"), t("9 Okt 2026"), WIB)
        hari = op.lama(masa, satuan("hari"), WIB)
        self.assertEqual(op.kali(a("50.000 IDR/hari"), hari), a("150.000 IDR"))
        self.assertEqual(op.bagi(hari, a("1 hari")), a("3"))

    def test_berat_volumetrik(self):
        """X1: 40 × 30 × 20 cm ÷ 5.000 cm³/kg = 4,8 kg."""
        volume = op.kali(op.kali(a("40 cm"), a("30 cm")), a("20 cm"))
        self.assertEqual(op.bagi(volume, a("5.000 cm³/kg")), a("4,8 kg"))

    def test_tambah_wajib_satuan_sama(self):
        self.assertTidakDapatDihitung("satuan tidak cocok", op.tambah,
                                      a("10 USD"), a("5.000 IDR"), WIB)
        self.assertTidakDapatDihitung("satuan tidak cocok", op.tambah,
                                      a("1 kg"), a("500 g"), WIB)

    def test_nol_tanpa_satuan_mengikuti_pasangannya(self):
        self.assertEqual(op.tambah(a("0"), a("5 IDR"), WIB), a("5 IDR"))
        self.assertTrue(op.banding("≤", a("0"), a("5 IDR"), WIB))
        self.assertTidakDapatDihitung("satuan tidak cocok", op.tambah,
                                      a("1"), a("5 IDR"), WIB)

    def test_bagi_nol(self):
        self.assertTidakDapatDihitung("bagi nol", op.bagi, a("5"), a("0 IDR"))

    def test_kosong_dipakai_menghitung(self):
        self.assertTidakDapatDihitung("nilai kosong", op.tambah, KOSONG, a("1"), WIB)
        self.assertTidakDapatDihitung("nilai kosong", op.banding, "=", KOSONG, a("1"), WIB)


class Pangkat(DasarUji):
    """06 §2.5: pangkat bilangan bulat."""

    def test_bilangan_bulat(self):
        self.assertEqual(op.pangkat(a("1,01"), a("2")), a("1,0201"))
        self.assertEqual(op.pangkat(a("3 cm"), a("3")), a("27 cm³"))
        self.assertEqual(op.pangkat(a("2"), a("−2")), a("0,25"))
        self.assertTidakDapatDihitung("bagi nol", op.pangkat, a("0"), a("−1"))

    def test_bukan_bilangan_bulat(self):
        """Pangkat pecahan bukan bagian inti (keputusan 0045)."""
        with self.assertRaises(KesalahanTulisan):
            op.pangkat(a("2"), a("0,5"))
        with self.assertRaises(KesalahanTulisan):
            op.pangkat(a("2"), a("2 kg"))


class KelipatanBawah(DasarUji):
    """HITUNG-56. Cara membulatkan yang memakainya diuji di uji_pustaka."""

    def test_kelipatan_terbesar_yang_tidak_lebih(self):
        self.assertEqual(op.kelipatan_bawah(a("4,8 kg"), a("0,5 kg")), a("4,5 kg"))
        self.assertEqual(op.kelipatan_bawah(a("5 kg"), a("0,5 kg")), a("5 kg"))
        self.assertEqual(op.kelipatan_bawah(a("0,125"), a("0,01")), a("0,12"))

    def test_negatif(self):
        """06 §2.5: kelipatan_bawah(−4,8 kg, ke: 0,5 kg) = −5 kg."""
        self.assertEqual(op.kelipatan_bawah(a("−4,8 kg"), a("0,5 kg")), a("−5 kg"))
        self.assertEqual(op.kelipatan_bawah(a("−5 kg"), a("0,5 kg")), a("−5 kg"))

    def test_satuan_wajib_sama(self):
        self.assertTidakDapatDihitung("satuan tidak cocok", op.kelipatan_bawah,
                                      a("4,8 kg"), a("1 IDR"))
        self.assertEqual(op.kelipatan_bawah(a("0"), a("1 IDR")), a("0 IDR"))

    def test_kelipatan_wajib_lebih_dari_nol(self):
        for ke in ("0", "−1"):
            with self.assertRaises(KesalahanTulisan):
                op.kelipatan_bawah(a("5"), a(ke))


class Ringkas(DasarUji):
    """06 §2.5, golongan Ringkas; uji kertas C2."""

    TUNGGU = ["10 menit", "25 menit", "15 menit", "40 menit", "20 menit"]

    def test_kumpulan_kosong(self):
        self.assertEqual(op.jumlah([]), a("0"))
        self.assertEqual(op.banyaknya(k()), a("0"))
        self.assertTrue(op.semua_benar([]))
        self.assertFalse(op.ada_yang([]))
        for f in (op.terkecil, op.terbesar):
            self.assertTidakDapatDihitung("kumpulan kosong", f, [], WIB)

    def test_jumlah_c2(self):
        self.assertEqual(op.jumlah([a(x) for x in self.TUNGGU]), a("110 menit"))

    def test_terkecil_dua_nilai_dan_waktu(self):
        self.assertEqual(op.terkecil([a("4.800.000 IDR"), a("1.200.000 IDR")], WIB),
                         a("1.200.000 IDR"))
        self.assertEqual(op.terbesar([t("1 Okt 2026"), t("5 Okt 2026")], WIB),
                         t("5 Okt 2026"))

    def test_nol_terpilih_mengikuti_satuan(self):
        """06 §2.8; uji kertas G2: terbesar(0, h.jam − 8 jam)."""
        for hasil in (op.terbesar([a("0"), a("−2 jam")], WIB),
                      op.terbesar([a("0"), a("0 jam")], WIB),
                      op.terkecil([a("0 jam"), a("0")], WIB)):
            self.assertTrue(op.sama_persis(hasil, a("0 jam")), hasil)
        self.assertTrue(op.sama_persis(op.terbesar([a("0"), a("3 jam")], WIB), a("3 jam")))

    def test_jumlah_satuan_campur(self):
        self.assertTidakDapatDihitung("satuan tidak cocok", op.jumlah,
                                      [a("1 IDR"), a("1 USD")])

    def test_semua_benar_dengan_kosong(self):
        self.assertTidakDapatDihitung("nilai kosong", op.semua_benar, [False, KOSONG])

    def test_satu(self):
        self.assertEqual(op.satu(k(a("16.200"))), a("16.200"))
        self.assertTidakDapatDihitung("bukan satu", op.satu, k())
        self.assertTidakDapatDihitung("bukan satu", op.satu, k(a("1"), a("2")))


class Pilih(DasarUji):
    """06 §2.5, golongan Pilih; keputusan 0043 butir 3."""

    def test_batas_kurang_dari_sama_dengan_o2(self):
        """Batas yang belum teruji di O2: pembelian tepat 10.000.000."""
        self.assertTrue(op.banding("≤", a("10.000.000 IDR"), a("10.000.000 IDR"), WIB))
        self.assertFalse(op.banding("≤", a("10.000.001 IDR"), a("10.000.000 IDR"), WIB))

    def test_rekaman_sama(self):
        draf, diajukan = Pilihan("contoh/dok/draf"), Pilihan("contoh/dok/diajukan")
        r1 = Rekaman({"dari": draf, "ke": diajukan})
        r2 = Rekaman({"ke": diajukan, "dari": draf})
        self.assertTrue(op.sama(r1, r2, WIB))
        self.assertFalse(op.sama(r1, Rekaman({"dari": draf}), WIB))

    def test_perpindahan_status_o3(self):
        draf, diajukan, diposting = (Pilihan(f"contoh/dok/{n}")
                                     for n in ("draf", "diajukan", "diposting"))
        boleh = k(Rekaman({"dari": draf, "ke": diajukan}))
        self.assertTrue(op.dalam(Rekaman({"dari": draf, "ke": diajukan}), boleh, WIB))
        self.assertFalse(op.dalam(Rekaman({"dari": draf, "ke": diposting}), boleh, WIB))

    def test_kumpulan_berurutan_sama(self):
        self.assertTrue(op.sama(k(a("1"), a("2")), k(a("1"), a("2")), WIB))
        self.assertFalse(op.sama(k(a("1"), a("2")), k(a("2"), a("1")), WIB))

    def test_kumpulan_tidak_berurutan_sama(self):
        """06 §2.5: sama tanpa melihat urutan,
        dengan banyak kemunculan yang sama."""
        self.assertTrue(op.sama(k(a("1"), a("2"), berurutan=False),
                                k(a("2"), a("1"), berurutan=False), WIB))
        self.assertTrue(op.sama(k(a("1"), a("2")), k(a("2"), a("1"), berurutan=False), WIB))
        self.assertFalse(op.sama(k(a("1"), a("1"), a("2"), berurutan=False),
                                 k(a("1"), a("2"), a("2"), berurutan=False), WIB))
        self.assertFalse(op.sama(k(a("1"), berurutan=False), k(berurutan=False), WIB))

    def test_jenis_berbeda(self):
        with self.assertRaises(KesalahanTulisan):
            op.sama(a("1"), True, WIB)

    def test_hal_dibandingkan_menurut_identitas(self):
        self.assertTrue(op.sama(Hal("h1", "tenda"), Hal("h1", "nama lain"), WIB))
        self.assertFalse(op.sama(Hal("h1"), Hal("h2"), WIB))


class Waktu(DasarUji):
    """HITUNG-26; 06 §2.7."""

    def test_rentang_setengah_terbuka(self):
        r = op.rentang(t("10 Okt 2026"), t("13 Okt 2026"), WIB)
        self.assertTrue(op.dalam(t("10 Okt 2026"), r, WIB))
        self.assertTrue(op.dalam(t("12 Okt 2026"), r, WIB))
        self.assertFalse(op.dalam(t("13 Okt 2026"), r, WIB))

    def test_hari_batas_p1(self):
        """Batas yang belum teruji di P1: sewa 5–8 Okt tidak lagi terhitung
        pada 8 Okt."""
        masa = op.rentang(t("5 Okt 2026"), t("8 Okt 2026"), WIB)
        self.assertTrue(op.dalam(t("7 Okt 2026"), masa, WIB))
        self.assertFalse(op.dalam(t("8 Okt 2026"), masa, WIB))

    def test_hari_batas_r1(self):
        """Batas yang belum teruji di R1: poin kedaluwarsa 15 Jan 2027 tidak
        berlaku lagi pada hari itu."""
        berlaku = op.rentang(t("15 Jan 2026"), t("15 Jan 2027"), WIB)
        self.assertTrue(op.dalam(t("14 Jan 2027"), berlaku, WIB))
        self.assertFalse(op.dalam(t("15 Jan 2027"), berlaku, WIB))

    def test_irisan(self):
        r1 = op.rentang(t("10 Okt 2026"), t("13 Okt 2026"), WIB)
        r2 = op.rentang(t("13 Okt 2026"), t("15 Okt 2026"), WIB)
        r3 = op.rentang(t("12 Okt 2026"), t("14 Okt 2026"), WIB)
        self.assertIs(op.irisan(r1, r2, WIB), KOSONG)
        self.assertEqual(op.irisan(r1, r3, WIB), Rentang(t("12 Okt 2026"), t("13 Okt 2026")))

    def test_bagian_rentang(self):
        r = op.rentang(t("1 Jan 2026"), t("1 Feb 2026"), WIB)
        self.assertEqual(op.bagian(r, "mulai"), t("1 Jan 2026"))
        self.assertEqual(op.bagian(r, "selesai"), t("1 Feb 2026"))

    def test_rentang_terbalik(self):
        """06 §2.5."""
        self.assertTidakDapatDihitung("waktu terbalik", op.rentang,
                                      t("13 Okt 2026"), t("10 Okt 2026"), WIB)

    def test_tambah_bulan_akhir_bulan(self):
        self.assertEqual(op.tambah(t("31 Jan 2026"), a("1 bulan"), WIB), t("28 Feb 2026"))
        self.assertEqual(op.tambah(t("31 Jan 2028"), a("1 bulan"), WIB), t("29 Feb 2028"))
        self.assertEqual(op.tambah(t("1 Jan 2026"), a("36 bulan"), WIB), t("1 Jan 2029"))
        self.assertEqual(op.kurang(t("1 Mar 2026"), a("1 hari"), WIB), t("28 Feb 2026"))

    def test_bulan_dan_tahun_hanya_untuk_tanggal(self):
        """HITUNG-53."""
        self.assertTidakDapatDihitung("satuan tidak cocok", op.tambah,
                                      t("1 Okt 2026"), a("12 jam"), WIB)
        self.assertTidakDapatDihitung("satuan tidak cocok", op.tambah,
                                      t("1 Okt 2026 09.00"), a("1 bulan"), WIB)
        self.assertTidakDapatDihitung("satuan tidak cocok", op.tambah,
                                      t("1 Okt 2026"), a("1,5 bulan"), WIB)
        self.assertTidakDapatDihitung("satuan tidak cocok", op.selisih,
                                      t("1 Okt 2026 09.00"), t("1 Des 2026 09.00"),
                                      satuan("bulan"), WIB)
        self.assertEqual(op.tambah(t("1 Okt 2026"), a("2 minggu"), WIB), t("15 Okt 2026"))
        self.assertEqual(op.tambah(t("1 Okt 2026"), a("48 jam"), WIB), t("3 Okt 2026"))

    def test_lama_bulan_utuh(self):
        bulan = satuan("bulan")
        self.assertEqual(op.lama(op.rentang(t("1 Jan 2026"), t("1 Jan 2029"), WIB), bulan, WIB),
                         a("36 bulan"))
        self.assertEqual(op.lama(op.rentang(t("15 Jan 2026"), t("14 Feb 2026"), WIB), bulan, WIB),
                         a("0 bulan"))
        self.assertEqual(op.lama(op.rentang(t("31 Jan 2026"), t("28 Feb 2026"), WIB), bulan, WIB),
                         a("1 bulan"))
        self.assertEqual(op.lama(op.rentang(t("1 Jan 2026"), t("31 Des 2027"), WIB),
                                 satuan("tahun"), WIB), a("1 tahun"))

    def test_selisih_bisa_negatif(self):
        """S4: kembali lebih cepat dari janji."""
        self.assertEqual(op.selisih(t("10 Okt 2026"), t("8 Okt 2026"), satuan("hari"), WIB),
                         a("−2 hari"))

    def test_selisih_saat_dalam_menit(self):
        self.assertEqual(op.selisih(t("6 Okt 2026 08.00"), t("6 Okt 2026 08.25"),
                                    satuan("menit"), WIB), a("25 menit"))

    def test_tanggal_dibandingkan_dengan_saat(self):
        """03 §4: harga baru sejak tanggal 1 November, pembayaran 00.30 WITA."""
        bayar = waktu("1 Nov 2026 00.30 WITA")
        self.assertTrue(op.banding("≤", t("1 Nov 2026"), bayar, zona("WITA")))
        self.assertFalse(op.banding("≤", t("1 Nov 2026"), bayar, zona("WIB")))

    def test_deret_bulanan_k4(self):
        r = op.rentang(t("1 Jan 2026"), op.tambah(t("1 Jan 2026"), a("36 bulan"), WIB), WIB)
        potongan = op.deret(r, a("1 bulan"), WIB)
        self.assertTrue(potongan.berurutan)
        self.assertEqual(len(potongan), 36)
        self.assertEqual(potongan.anggota[0], Rentang(t("1 Jan 2026"), t("1 Feb 2026")))
        self.assertEqual(potongan.anggota[-1], Rentang(t("1 Des 2028"), t("1 Jan 2029")))

    def test_deret_tanpa_pergeseran_akhir_bulan(self):
        r = op.rentang(t("31 Jan 2026"), t("31 Mar 2026"), WIB)
        potongan = op.deret(r, a("1 bulan"), WIB).anggota
        self.assertEqual(potongan, (Rentang(t("31 Jan 2026"), t("28 Feb 2026")),
                                    Rentang(t("28 Feb 2026"), t("31 Mar 2026"))))

    def test_deret_potongan_terakhir_berhenti_di_akhir(self):
        r = op.rentang(t("1 Okt 2026"), t("11 Okt 2026"), WIB)
        potongan = op.deret(r, a("1 minggu"), WIB).anggota
        self.assertEqual(potongan[-1], Rentang(t("8 Okt 2026"), t("11 Okt 2026")))


class Ubah(DasarUji):
    """HITUNG-25; NILAI-7; 06 §2.5, golongan Satuan."""

    def test_satuan_tetap(self):
        self.assertEqual(op.ubah(a("1 kg"), satuan("g")), a("1.000 g"))
        self.assertEqual(op.ubah(a("36 jam"), satuan("hari")), a("1,5 hari"))
        self.assertEqual(op.ubah(a("2 tahun"), satuan("bulan")), a("24 bulan"))
        self.assertEqual(op.ubah(a("50.000 IDR/hari"), satuan("IDR/jam")),
                         Angka(Fraction(50000, 24), satuan("IDR/jam")))

    def test_bulan_dan_hari_tidak_bisa_diubah(self):
        self.assertTidakDapatDihitung("satuan tidak cocok", op.ubah,
                                      a("1 bulan"), satuan("hari"))

    def test_mata_uang_tidak_diubah_di_inti(self):
        """Keputusan 0045: kurs adalah fakta, sehingga mata uang diubah
        dengan `ubah_uang` di pustaka hitung."""
        self.assertEqual(op.ubah(a("1.000.000 IDR"), satuan("IDR")), a("1.000.000 IDR"))
        self.assertTidakDapatDihitung("satuan tidak cocok", op.ubah, a("100 USD"), satuan("IDR"))
        self.assertTidakDapatDihitung("satuan tidak cocok", op.ubah,
                                      a("100 USD/hari"), satuan("IDR/jam"))

    def test_satuan_sebagai_pilihan(self):
        """K2: k.dari = satuan(p.harga)."""
        self.assertEqual(op.satuan(a("100 USD")), op.satuan_sebagai_pilihan(satuan("USD")))
        self.assertNotEqual(op.satuan(a("100 USD")), op.satuan(a("100 IDR")))


class NilaiAntara(DasarUji):
    """06 §2.5 dan §2.6."""

    def test_rekaman_dengan(self):
        r = Rekaman({"jumlah": a("10"), "harga": a("100.000 IDR")})
        r2 = op.dengan(r, "jumlah", a("5"))
        self.assertEqual(op.bagian(r2, "jumlah"), a("5"))
        self.assertEqual(op.bagian(r, "jumlah"), a("10"))
        with self.assertRaises(KesalahanTulisan):
            op.dengan(r, "diskon", a("1"))

    def test_bagian_dari_kosong(self):
        self.assertIs(op.bagian(KOSONG, "jumlah"), KOSONG)

    def test_tambah_akhir(self):
        self.assertEqual(op.tambah_akhir(k(a("1")), a("2")), k(a("1"), a("2")))
        with self.assertRaises(KesalahanTulisan):
            op.tambah_akhir(k(berurutan=False), a("1"))

    def test_kelompokkan_m1(self):
        pipa, ban = Hal("pipa"), Hal("ban")
        baris = [Rekaman({"barang": pipa, "jumlah": a("4")}),
                 Rekaman({"barang": ban, "jumlah": a("1")}),
                 Rekaman({"barang": ban, "jumlah": a("1")})]
        hasil = op.kelompokkan([(b, b.baca("barang")) for b in baris], True, WIB)
        self.assertFalse(hasil.berurutan)
        jumlah = {g.baca("kunci").identitas: op.jumlah([x.baca("jumlah") for x in
                                                        g.baca("anggota").anggota])
                  for g in hasil.anggota}
        self.assertEqual(jumlah, {"pipa": a("4"), "ban": a("2")})

    def test_gabung(self):
        self.assertEqual(op.gabung([k(a("1")), k(), k(a("2"), a("3"))], True),
                         k(a("1"), a("2"), a("3")))


class Urut(DasarUji):
    """HITUNG-18; 06 §2.6 pemecah seri, hal sebagai kunci, dan anggota yang
    sama persis."""

    @staticmethod
    def seri(x):
        return (x.identitas,) if isinstance(x, Hal) else None

    def test_seri_dipecah_pemecah_seri(self):
        """P2: dua mutasi pada tanggal yang sama."""
        m1, m2, m3 = Hal("m1"), Hal("m2"), Hal("m3")
        pasangan = [(m3, t("7 Okt 2026")), (m2, t("5 Okt 2026")), (m1, t("5 Okt 2026"))]
        self.assertEqual(op.urutkan(pasangan, False, self.seri, WIB), [m1, m2, m3])

    def test_seri_bukan_hal(self):
        pasangan = [(a("2"), a("1")), (a("1"), a("1"))]
        self.assertEqual(op.urutkan(pasangan, True, self.seri, WIB), [a("2"), a("1")])
        self.assertTidakDapatDihitung("urutan tidak tentu", op.urutkan,  # HITUNG-18
                                      pasangan, False, self.seri, WIB)

    def test_hal_sebagai_kunci(self):
        """Rekaman diurutkan menurut hal yang disebutnya."""
        a1, a2 = Hal("a1"), Hal("a2")
        r1, r2 = Rekaman({"ruang": a2}), Rekaman({"ruang": a1})
        pasangan = [(r1, a2), (r2, a1)]
        self.assertEqual(op.urutkan(pasangan, False, self.seri, WIB), [r2, r1])

    def test_sama_persis_tidak_memerlukan_pemecah_seri(self):
        """Dua angka 7 dari kumpulan yang tidak berurutan (keputusan 0045)."""
        pasangan = [(a("7"), a("7")), (a("3"), a("3")), (a("7"), a("7"))]
        self.assertEqual(op.urutkan(pasangan, False, self.seri, WIB), [a("3"), a("7"), a("7")])
        r = [(Rekaman({"x": a("1")}), a("1")), (Rekaman({"x": a("1")}), a("1"))]
        self.assertEqual(len(op.urutkan(r, False, self.seri, WIB)), 2)

    def test_sama_tetapi_tidak_persis(self):
        """0 dan 0 IDR sama menurut `=`, tetapi bisa dibedakan."""
        pasangan = [(a("0"), a("1")), (a("0 IDR"), a("1"))]
        self.assertTidakDapatDihitung("urutan tidak tentu", op.urutkan,
                                      pasangan, False, self.seri, WIB)

    def test_sama_persis(self):
        self.assertTrue(op.sama_persis(a("7"), a("7,0")))
        self.assertFalse(op.sama_persis(a("0"), a("0 IDR")))
        self.assertFalse(op.sama_persis(t("1 Okt 2026"), waktu("1 Okt 2026 00.00", WIB)))
        self.assertFalse(op.sama_persis(k(a("1"), a("2"), berurutan=False),
                                        k(a("2"), a("1"), berurutan=False)))
        self.assertFalse(op.sama_persis(k(a("1")), k(a("1"), berurutan=False)))


if __name__ == "__main__":
    unittest.main()
