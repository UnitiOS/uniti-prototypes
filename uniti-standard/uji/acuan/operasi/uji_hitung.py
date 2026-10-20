"""Uji untuk penilai dan pemeriksa aksi, dengan contoh kecil dalam notasi acuan.

Setiap uji menulis modul dan contoh, lalu memeriksa status contoh itu:
lulus, gagal, belum diatur, atau kesalahan tulisan.
"""

import unittest

from program.baca import baca
from program.contoh import jalankan
from program.susunan import Susunan


def status(teks):
    """Status setiap contoh, menurut nama contohnya."""
    return {lap.contoh.rpartition("/")[2]: (lap.status, lap.keterangan)
            for lap in jalankan(Susunan(baca(teks)))}


GUDANG = """
modul uniti/persediaan@v1

konsep Barang
sifat stok_awal : angka (posisi)

hitungan Barang.tersedia : angka (posisi), terbuka:
  ini.stok_awal + jumlah(sumbangan)

contoh tanpa_modul_sewa
  macam        hitung
  nama         Tanpa modul sewa
  penjelasan   Modul sewa tidak dipasang, jadi tidak ada yang menyumbang.
  fakta        dicatat 1 Okt 2026
    tenda  jenis      Barang       berlaku 1 Okt 2026
    tenda  stok_awal  5            berlaku 1 Okt 2026
  tanya        tenda.tersedia   T: 7 Okt 2026   D: 7 Okt 2026
  hasil        5

modul rudi/sewa@v1
  pakai uniti/persediaan@v1

konsep Sewa
sifat barang : rujukan Barang
sifat mulai : tanggal
sifat selesai : tanggal

sumbangan sedang_disewa ke Barang.tersedia:
  − banyaknya(semua(Sewa, s: s.barang = ini
                             dan T dalam rentang(s.mulai, s.selesai)))

contoh satu_disewa
  macam        hitung
  nama         Satu tenda sedang disewa
  penjelasan   Stok 5, satu sedang disewa, tersedia 4.
  fakta        dicatat 1 Okt 2026
    tenda  jenis      Barang       berlaku 1 Okt 2026
    tenda  stok_awal  5            berlaku 1 Okt 2026
    r1     jenis      Sewa         berlaku 1 Okt 2026
    r1     barang     tenda        berlaku 1 Okt 2026
    r1     mulai      6 Okt 2026   berlaku 1 Okt 2026
    r1     selesai    9 Okt 2026   berlaku 1 Okt 2026
  tanya        tenda.tersedia   T: 7 Okt 2026   D: 7 Okt 2026
  hasil        4

contoh sudah_kembali
  macam        hitung
  nama         Tenda sudah kembali
  penjelasan   Pada 9 Oktober sewanya sudah selesai.
  fakta        sama dengan satu_disewa
  tanya        tenda.tersedia   T: 9 Okt 2026   D: 9 Okt 2026
  hasil        5
"""


class Sumbangan(unittest.TestCase):
    """06 §2.11, HITUNG-35 dan HITUNG-49."""

    def test_hanya_dari_modul_yang_terpasang(self):
        hasil = status(GUDANG)
        self.assertEqual(hasil["satu_disewa"][0], "lulus")
        self.assertEqual(hasil["sudah_kembali"][0], "lulus")

    def test_tanpa_penyumbang(self):
        self.assertEqual(status(GUDANG)["tanpa_modul_sewa"][0], "lulus")

    def test_fakta_dari_modul_yang_tidak_dipakai(self):
        """Contoh di kamus tidak bisa memakai fakta contoh milik modul sewa,
        karena modul itu tidak dipakai kamus (HITUNG-17)."""
        awal = GUDANG.index("  fakta        dicatat 1 Okt 2026")
        akhir = GUDANG.index("  tanya        tenda.tersedia")
        teks = (GUDANG[:awal] + "  fakta        sama dengan rudi/sewa/satu_disewa\n"
                + GUDANG[akhir:])
        self.assertEqual(status(teks)["tanpa_modul_sewa"][0], "kesalahan tulisan")

    def test_sumbangan_di_hitungan_tertutup(self):
        teks = GUDANG.replace("angka (posisi), terbuka:", "angka (posisi), tertutup:")
        self.assertEqual(status(teks)["satu_disewa"][0], "kesalahan tulisan")

    def test_alasan_sumbangan_tidak_bergantung_urutan_pasang(self):
        """06 §2.9 (keputusan 0054): sumbangan tidak punya urutan hitung, jadi
        yang dilaporkan macam alasan yang paling atas di tabel."""
        for urutan in ("bagi kosong", "kosong bagi"):
            pakai = "\n".join(f"  pakai acuan/{m}@v1" for m in urutan.split())
            self.assertEqual(status(DUA_SUMBANGAN.format(pakai=pakai))["c"][0], "lulus", urutan)


DUA_SUMBANGAN = """
modul acuan/total@v1

konsep Barang
sifat harga : angka (posisi)

hitungan Barang.total : angka (posisi), terbuka:
  jumlah(sumbangan)

modul acuan/bagi@v1
  pakai acuan/total@v1

sumbangan dibagi_nol ke Barang.total:
  ini.harga ÷ 0

modul acuan/kosong@v1
  pakai acuan/total@v1

sifat sisa : angka (posisi)

sumbangan dari_kosong ke Barang.total:
  ini.sisa + 1

modul acuan/toko@v1
  pakai acuan/total@v1
{pakai}

contoh c
  macam        hitung
  nama         Dua sumbangan gagal
  penjelasan   Satu gagal karena bagi nol, satu karena nilai kosong.
  fakta        dicatat 1 Okt 2026
    b  jenis  Barang  berlaku 1 Okt 2026
    b  harga  5       berlaku 1 Okt 2026
  tanya        b.total   T: 1 Okt 2026   D: 1 Okt 2026
  hasil        tidak dapat dihitung: nilai kosong
"""


def satu_contoh(modul, fakta, tanya, hasil, zona="WIB"):
    return f"""
modul contoh/uji@v1

{modul}

contoh c
  macam        hitung
  nama         Uji
  penjelasan   Uji.
  zona         {zona}
  fakta        dicatat 1 Okt 2026
{fakta}
  tanya        {tanya}
  hasil        {hasil}
"""


BIAYA = """
konsep Bagian
sifat komponen : rujukan Bagian, banyak
sifat biaya_sendiri : angka (uang, posisi)

hitungan Bagian.biaya : angka (uang, posisi), tertutup:
  ini.biaya_sendiri + jumlah(ini.komponen, k: k.biaya)
"""

SEPEDA = """\
    sepeda  jenis          Bagian       berlaku 1 Okt 2026
    sepeda  biaya_sendiri  100.000 IDR  berlaku 1 Okt 2026
    sepeda  komponen       roda         berlaku 1 Okt 2026
    roda    jenis          Bagian       berlaku 1 Okt 2026
    roda    biaya_sendiri  50.000 IDR   berlaku 1 Okt 2026"""


class Rekursi(unittest.TestCase):
    """06 §2.5 tingkat 3, HITUNG-13."""

    def test_rekursi_untuk_hal_lain(self):
        hasil = status(satu_contoh(BIAYA, SEPEDA, "sepeda.biaya  T: 1 Okt 2026  D: 1 Okt 2026",
                                   "150.000 IDR"))
        self.assertEqual(hasil["c"][0], "lulus", hasil)

    def test_putaran(self):
        fakta = SEPEDA + "\n    roda    komponen       sepeda       berlaku 1 Okt 2026"
        hasil = status(satu_contoh(BIAYA, fakta, "sepeda.biaya  T: 1 Okt 2026  D: 1 Okt 2026",
                                   "tidak dapat dihitung: putaran"))
        self.assertEqual(hasil["c"][0], "lulus", hasil)


HARGA = """
konsep Barang
sifat harga : angka (uang, posisi)
sifat mutasi : angka (uang, tanpa_arah)

hitungan Barang.sepertiga : angka (uang, posisi), tertutup:
  ini.harga ÷ 3

hitungan Barang.sepertiga_bulat : angka (uang, posisi), tertutup:
  kelipatan_bawah(ini.harga ÷ 3, ke: 1 IDR)

hitungan Barang.selisih_harga : angka (uang, tanpa_arah), tertutup:
  ini.mutasi − ini.harga

hitungan Barang.dengan_cadangan : angka (uang, posisi), tertutup:
  misalkan cadangan = ini.harga ÷ 0
  ini.harga

hitungan Barang.cadangan_dipakai : angka (uang, posisi), tertutup:
  misalkan cadangan = ini.harga ÷ 0
  cadangan

hitungan Barang.total_mahal : angka (uang, posisi), tertutup:
  jumlah(semua(Barang, x: x.harga > 1.000 IDR), x: x.harga)

bantu pertama(a, b) : angka:
  a

hitungan Barang.argumen_tidak_dipakai : angka (uang, posisi), tertutup:
  pertama(ini.harga, ini.harga ÷ 0)

hitungan Barang.argumen_dipakai : angka (uang, posisi), tertutup:
  pertama(ini.harga ÷ 0, ini.harga)

bantu sendiri(n) : angka:
  sendiri(n)

hitungan Barang.bantu_memakai_dirinya : angka (uang, posisi), tertutup:
  sendiri(ini.harga)

hitungan Barang.bantu_di_argumen_bantu : angka (uang, posisi), tertutup:
  pertama(pertama(ini.harga, 0 IDR), 0 IDR)

hitungan Barang.tarif_kali_hari : angka (uang, posisi), tertutup:
  ini.harga ÷ 1 hari × 3 hari

hitungan Barang.tarif_kali_jam : angka (uang, posisi), tertutup:
  ini.harga ÷ 1 hari × 72 jam
"""


def harga(tanya, hasil, fakta_tambahan=""):
    fakta = ("    b  jenis   Barang      berlaku 1 Okt 2026\n"
             "    f1: b  harga   100 IDR     berlaku 1 Okt 2026\n"
             "    b  mutasi  40 IDR      berlaku 1 Okt 2026" + fakta_tambahan)
    return status(satu_contoh(HARGA, fakta, tanya, hasil))["c"]


class HasilSifatHitungan(unittest.TestCase):
    """HITUNG-21, 06 §2.10."""

    def test_perlu_dibulatkan(self):
        self.assertEqual(harga("b.sepertiga  T: 1 Okt 2026  D: 1 Okt 2026",
                               "tidak dapat dihitung: perlu dibulatkan")[0], "lulus")
        self.assertEqual(harga("b.sepertiga_bulat  T: 1 Okt 2026  D: 1 Okt 2026",
                               "33 IDR")[0], "lulus")

    def test_melanggar_arah(self):
        self.assertEqual(harga("b.selisih_harga  T: 1 Okt 2026  D: 1 Okt 2026",
                               "tidak dapat dihitung: melanggar arah")[0], "lulus")

    def test_misalkan_hanya_dihitung_bila_dipakai(self):
        """HITUNG-51."""
        self.assertEqual(harga("b.dengan_cadangan  T: 1 Okt 2026  D: 1 Okt 2026",
                               "100 IDR")[0], "lulus")
        self.assertEqual(harga("b.cadangan_dipakai  T: 1 Okt 2026  D: 1 Okt 2026",
                               "tidak dapat dihitung: bagi nol")[0], "lulus")

    def test_argumen_bantu_hanya_dihitung_bila_dipakai(self):
        """HITUNG-51, keputusan 0045."""
        self.assertEqual(harga("b.argumen_tidak_dipakai  T: 1 Okt 2026  D: 1 Okt 2026",
                               "100 IDR")[0], "lulus")
        self.assertEqual(harga("b.argumen_dipakai  T: 1 Okt 2026  D: 1 Okt 2026",
                               "tidak dapat dihitung: bagi nol")[0], "lulus")

    def test_bantu_tanpa_konsep_memakai_dirinya(self):
        """HITUNG-12."""
        self.assertEqual(harga("b.bantu_memakai_dirinya  T: 1 Okt 2026  D: 1 Okt 2026",
                               "100 IDR")[0], "kesalahan tulisan")

    def test_bantu_di_argumen_bantu_bukan_memakai_dirinya(self):
        """HITUNG-12: argumen `pertama(…)` milik aturan pemanggil, walaupun
        baru dihitung di dalam `pertama` (HITUNG-51). Uji kertas M1."""
        self.assertEqual(harga("b.bantu_di_argumen_bantu  T: 1 Okt 2026  D: 1 Okt 2026",
                               "100 IDR")[0], "lulus")

    def test_hal_yang_belum_tergolong(self):
        """HITUNG-54: b belum Barang pada 30 Sep."""
        self.assertEqual(harga("b.sepertiga_bulat  T: 30 Sep 2026  D: 1 Okt 2026",
                               "kosong")[0], "lulus")

    def test_nol_tanpa_satuan(self):
        """HITUNG-55: jumlah atas kumpulan
        kosong adalah 0 tanpa satuan, padahal totalnya dalam uang."""
        self.assertEqual(harga("b.total_mahal  T: 1 Okt 2026  D: 1 Okt 2026",
                               "tidak dapat dihitung: satuan tidak cocok")[0], "lulus")

    def test_kode_berbeda_tidak_saling_meniadakan(self):
        """06 §2.8 (keputusan 0054): hari dan hari saling meniadakan, hari dan
        jam tidak, karena itu konversi. IDR·jam/hari bukan satuan uang."""
        self.assertEqual(harga("b.tarif_kali_hari  T: 1 Okt 2026  D: 1 Okt 2026",
                               "300 IDR")[0], "lulus")
        self.assertEqual(harga("b.tarif_kali_jam  T: 1 Okt 2026  D: 1 Okt 2026",
                               "300 IDR")[0], "kesalahan tulisan")

    def test_hasil_yang_salah_membuat_contoh_gagal(self):
        self.assertEqual(harga("b.sepertiga_bulat  T: 1 Okt 2026  D: 1 Okt 2026",
                               "33,33 IDR")[0], "gagal")
        self.assertEqual(harga("b.sepertiga_bulat  T: 1 Okt 2026  D: 1 Okt 2026",
                               "33 USD")[0], "gagal")


class MembacaFakta(unittest.TestCase):
    """01 §2.5: pembacaan pada dua waktu dan keenam ragam."""

    def test_koreksi_hanya_terbaca_sesudah_dicatat(self):
        koreksi = "\n    b  harga  120 IDR  berlaku 1 Okt 2026  dicatat 5 Okt 2026  mengoreksi f1"
        self.assertEqual(harga("b.harga  T: 10 Okt 2026  D: 4 Okt 2026", "100 IDR", koreksi)[0],
                         "lulus")
        self.assertEqual(harga("b.harga  T: 10 Okt 2026  D: 5 Okt 2026", "120 IDR", koreksi)[0],
                         "lulus")

    def test_pengakhiran_dan_penarikan(self):
        akhir = "\n    b  harga  berlaku 3 Okt 2026  dicatat 5 Okt 2026  mengakhiri f1"
        self.assertEqual(harga("b.harga  T: 2 Okt 2026  D: 6 Okt 2026", "100 IDR", akhir)[0], "lulus")
        self.assertEqual(harga("b.harga  T: 3 Okt 2026  D: 6 Okt 2026", "kosong", akhir)[0], "lulus")
        tarik = "\n    b  harga  berlaku 1 Okt 2026  dicatat 5 Okt 2026  menarik f1"
        self.assertEqual(harga("b.harga  T: 2 Okt 2026  D: 6 Okt 2026", "kosong", tarik)[0], "lulus")

    def test_penggantian_atas_fakta_yang_dikoreksi(self):
        """01 §2.5 langkah 3: koreksi ikut diganti."""
        lain = ("\n    f2: b  harga  150 IDR  berlaku 1 Nov 2026  dicatat 2 Okt 2026  mengganti f1"
                "\n    b  harga  120 IDR  berlaku 1 Okt 2026  dicatat 5 Okt 2026  mengoreksi f1")
        self.assertEqual(harga("b.harga  T: 10 Okt 2026  D: 6 Okt 2026", "120 IDR", lain)[0],
                         "lulus")
        self.assertEqual(harga("b.harga  T: 2 Nov 2026  D: 6 Okt 2026", "150 IDR", lain)[0],
                         "lulus")
        akhir = ("\n    b  harga  berlaku 1 Nov 2026  dicatat 2 Okt 2026  mengakhiri f1"
                 "\n    b  harga  120 IDR  berlaku 1 Okt 2026  dicatat 5 Okt 2026  mengoreksi f1")
        self.assertEqual(harga("b.harga  T: 2 Nov 2026  D: 6 Okt 2026", "kosong", akhir)[0],
                         "lulus")

    def test_sasaran_wajib_berlabel(self):
        tanpa = "\n    b  harga  120 IDR  berlaku 1 Okt 2026  dicatat 5 Okt 2026  mengoreksi f9"
        self.assertEqual(harga("b.harga  T: 10 Okt 2026  D: 6 Okt 2026", "120 IDR", tanpa)[0],
                         "kesalahan tulisan")


SEWA = """
modul contoh/uji@v1

konsep Barang
konsep Sewa
sifat barang : rujukan Barang
sifat mulai : tanggal

berlaku untuk Sewa:
  barang   wajib
  mulai    wajib

contoh c
  macam        tolak
  nama         Uji
  penjelasan   Uji.
  fakta        dicatat 1 Okt 2026
    tenda  jenis  Barang  berlaku 1 Okt 2026
    meja   jenis  Sewa    berlaku 1 Okt 2026
  aksi         dicatat 2 Okt 2026
{aksi}
  hasil        {hasil}
"""


class AturanBentuk(unittest.TestCase):
    """04 §2.7: KONSEP-6, KONSEP-18, NILAI-16; 08 §2.4."""

    def jalan(self, aksi, hasil):
        return status(SEWA.format(aksi=aksi, hasil=hasil))["c"]

    def test_sifat_wajib_terlupa(self):
        aksi = ("    r1  jenis   Sewa   berlaku 2 Okt 2026\n"
                "    r1  barang  tenda  berlaku 2 Okt 2026")
        self.assertEqual(self.jalan(aksi, "ditolak oleh KONSEP-18, hal r1")[0], "lulus")
        self.assertEqual(self.jalan(aksi, "diterima")[0], "gagal")

    def test_rujukan_ke_konsep_lain(self):
        aksi = ("    r1  jenis   Sewa         berlaku 2 Okt 2026\n"
                "    r1  barang  meja         berlaku 2 Okt 2026\n"
                "    r1  mulai   2 Okt 2026   berlaku 2 Okt 2026")
        self.assertEqual(self.jalan(aksi, "ditolak oleh NILAI-16, hal r1")[0], "lulus")

    def test_sifat_tidak_berlaku_untuk_jenisnya(self):
        aksi = "    tenda  mulai  2 Okt 2026  berlaku 2 Okt 2026"
        self.assertEqual(self.jalan(aksi, "ditolak oleh KONSEP-6")[0], "lulus")

    def test_lengkap_diterima(self):
        aksi = ("    r1  jenis   Sewa         berlaku 2 Okt 2026\n"
                "    r1  barang  tenda        berlaku 2 Okt 2026\n"
                "    r1  mulai   2 Okt 2026   berlaku 2 Okt 2026")
        self.assertEqual(self.jalan(aksi, "diterima")[0], "lulus")


if __name__ == "__main__":
    unittest.main()
