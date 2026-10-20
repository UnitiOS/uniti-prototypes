"""Nilai di dalam penghitung acuan.

Mengikuti bentuk/03-nilai.md, bentuk/06-aturan-hitung.md §2.6 sampai §2.9,
dan lampiran/A-tata-tulis.md §2.3 dan §2.4.

Tiga macam kegagalan dibedakan dengan tegas:

- TidakDapatDihitung: hasil hitungan yang sah menurut 06 §2.9.
- BelumDiatur: keadaan yang artinya belum ditetapkan standar. Penghitung
  berhenti, dan keadaan itu menjadi temuan, bukan tebakan.
- KesalahanTulisan: aturan atau contoh yang ditulis salah, misalnya
  membandingkan teks dengan angka.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass
from fractions import Fraction


# --- Kegagalan --------------------------------------------------------------

class BelumDiatur(Exception):
    """Keadaan yang artinya belum ditetapkan standar."""


class KesalahanTulisan(Exception):
    """Aturan atau contoh yang tidak sesuai bentuk atau tata tulis."""


# 06 §2.9: daftar macam alasan, tertutup.
MACAM_ALASAN = frozenset({
    "nilai kosong", "bagi nol", "bukan satu", "kumpulan kosong",
    "satuan tidak cocok", "perlu dibulatkan",
    "melanggar arah", "putaran", "dihitamkan", "dinyatakan aturan",
    "waktu terbalik", "urutan tidak tentu",
})

# Urutan tabel di 06 §2.9. Bila anggota yang gagal tidak punya urutan hitung,
# yang dilaporkan adalah macam yang paling atas (keputusan 0054).
URUTAN_ALASAN = (
    "nilai kosong", "bagi nol", "bukan satu", "kumpulan kosong",
    "satuan tidak cocok", "perlu dibulatkan", "melanggar arah", "putaran",
    "waktu terbalik", "urutan tidak tentu", "dihitamkan", "dinyatakan aturan",
)


class TidakDapatDihitung(Exception):
    """Hasil yang tidak dapat dihitung, beserta macam alasannya.

    Dipakai sebagai pengecualian supaya ia menular dengan sendirinya
    (HITUNG-30). Bagian ungkapan yang tidak dihitung tidak pernah
    menimbulkannya.
    """

    def __init__(self, macam: str, keterangan: str):
        if macam not in MACAM_ALASAN:  # HITUNG-28
            raise ValueError(f"macam alasan tidak dikenal: {macam}")
        super().__init__(f"{macam}: {keterangan}")
        self.macam = macam
        self.keterangan = keterangan
        self.letak: list[str] = []  # diisi penilai: aturan, hal, dan T


class _Kosong:
    """Tidak ada nilai (06 §2.9)."""

    def __repr__(self) -> str:
        return "kosong"


KOSONG = _Kosong()


# --- Satuan -----------------------------------------------------------------

# isi/daftar-kode §3: kode satuan seperti ditulis di notasi acuan, kelompok
# yang bisa diubah satu sama lain, besarnya dalam satuan dasar kelompok itu,
# dan kodenya di daftar `uniti/satuan/Satuan`.
_SATUAN_TETAP: dict[str, tuple[str, Fraction, str]] = {
    "detik": ("waktu", Fraction(1), "s"),
    "menit": ("waktu", Fraction(60), "min"),
    "jam": ("waktu", Fraction(3600), "h"),
    "hari": ("waktu", Fraction(86400), "d"),
    "minggu": ("waktu", Fraction(604800), "wk"),
    "bulan": ("kalender", Fraction(1), "bulan"),
    "tahun": ("kalender", Fraction(12), "tahun"),
    "g": ("massa", Fraction(1), "g"),
    "kg": ("massa", Fraction(1000), "kg"),
    "mm": ("panjang", Fraction(1, 1000), "mm"),
    "cm": ("panjang", Fraction(1, 100), "cm"),
    "m": ("panjang", Fraction(1), "m"),
    "km": ("panjang", Fraction(1000), "km"),
}

_BESARAN = {"waktu": "lama_waktu", "kalender": "lama_waktu",
            "massa": "massa", "panjang": "panjang"}

MATA_UANG = frozenset({"IDR", "USD"})  # kode ISO 4217 di isi/daftar-kode


def kelompok_kode(kode: str) -> tuple[str, Fraction | None]:
    """Kelompok sebuah kode satuan, dan besarnya dalam satuan dasar.

    Mata uang membentuk kelompok sendiri-sendiri tanpa besaran tetap,
    karena kurs dicatat sebagai fakta (HITUNG-25).
    """
    if kode in _SATUAN_TETAP:
        return _SATUAN_TETAP[kode][:2]
    if kode in MATA_UANG:
        return ("uang:" + kode, None)
    raise KesalahanTulisan(f"satuan tidak dikenal: {kode}")


def kode_daftar(kode: str) -> str:
    """Kode sebuah satuan di daftar kode: `hari` ditulis untuk UCUM `d`."""
    kelompok_kode(kode)
    return _SATUAN_TETAP[kode][2] if kode in _SATUAN_TETAP else kode


def tabel_satuan() -> dict[str, tuple[str, str]]:
    """Kode daftar → (cara menulis, besaran), untuk dibandingkan dengan
    isi/daftar-kode."""
    tabel = {k: (k, "uang") for k in MATA_UANG}
    for tulis, (kelompok, _, kode) in _SATUAN_TETAP.items():
        tabel[kode] = (tulis, _BESARAN[kelompok])
    return tabel


_PANGKAT_TULIS = {2: "²", 3: "³"}
_PANGKAT_BACA = {"²": 2, "³": 3}


@dataclass(frozen=True)
class Satuan:
    """Satuan sebuah angka: kode-kode dengan pangkatnya, urut menurut kode."""

    unsur: tuple[tuple[str, int], ...] = ()

    @staticmethod
    def dari(peta: dict[str, int]) -> Satuan:
        return Satuan(tuple(sorted((k, p) for k, p in peta.items() if p)))

    @property
    def murni(self) -> bool:
        return not self.unsur

    def kali(self, lain: Satuan, tanda: int = 1) -> Satuan:
        peta = dict(self.unsur)
        for kode, p in lain.unsur:
            peta[kode] = peta.get(kode, 0) + tanda * p
        return Satuan.dari(peta)

    def bagi(self, lain: Satuan) -> Satuan:
        return self.kali(lain, -1)

    def pangkat(self, n: int) -> Satuan:
        return Satuan.dari({k: p * n for k, p in self.unsur})

    def __str__(self) -> str:
        def tulis(kode: str, p: int) -> str:
            if p == 1:
                return kode
            if p in _PANGKAT_TULIS:
                return kode + _PANGKAT_TULIS[p]
            raise BelumDiatur(f"pangkat satuan {p} belum punya cara tulis")
        atas = [tulis(k, p) for k, p in self.unsur if p > 0]
        bawah = [tulis(k, -p) for k, p in self.unsur if p < 0]
        teks = "·".join(atas) if atas else "1"
        for b in bawah:
            teks += "/" + b
        return teks if self.unsur else ""


MURNI = Satuan()

BESARAN = frozenset({"uang", "lama_waktu", "massa", "panjang"})


def besaran(s: Satuan) -> dict[str, int] | None:
    """Besaran sebuah satuan: {uang: 1, lama_waktu: −1} untuk IDR/hari.

    Kode yang berbeda tidak saling meniadakan, walaupun besarannya sama:
    IDR·jam/hari tidak punya besaran, karena jam dan hari hanya bisa saling
    meniadakan lewat konversi (06 §2.8, keputusan 0054). Hasilnya None."""
    peta: dict[str, int] = {}
    tanda: dict[str, set[int]] = {}
    for kode, p in s.unsur:
        kelompok = kelompok_kode(kode)[0]
        nama = "uang" if kelompok.startswith("uang:") else _BESARAN[kelompok]
        peta[nama] = peta.get(nama, 0) + p
        tanda.setdefault(nama, set()).add(1 if p > 0 else -1)
    if any(len(t) > 1 for t in tanda.values()):
        return None
    return {k: p for k, p in peta.items() if p}


def satuan(teks: str) -> Satuan:
    """Membaca satuan menurut lampiran A §2.4: `IDR/hari`, `cm³/kg`.

    Dibaca dari kiri: `a/b·c` adalah (a/b)·c.
    """
    peta: dict[str, int] = {}
    tanda = 1
    for i, bagian in enumerate(re.split(r"(/|·)", teks.strip())):
        if i % 2 == 1:
            tanda = -1 if bagian == "/" else 1
            continue
        p = 1
        if bagian and bagian[-1] in _PANGKAT_BACA:
            p = _PANGKAT_BACA[bagian[-1]]
            bagian = bagian[:-1]
        kelompok_kode(bagian)
        peta[bagian] = peta.get(bagian, 0) + tanda * p
    return Satuan.dari(peta)


# --- Angka ------------------------------------------------------------------

@dataclass(frozen=True)
class Angka:
    """Angka pasti, boleh bersatuan (03 §2.2, 06 §2.8)."""

    nilai: Fraction
    satuan: Satuan = MURNI

    def __post_init__(self) -> None:
        if not isinstance(self.nilai, Fraction):
            object.__setattr__(self, "nilai", Fraction(self.nilai))

    def __str__(self) -> str:
        teks = tulis_bilangan(self.nilai)
        return f"{teks} {self.satuan}" if not self.satuan.murni else teks


def berujung(x: Fraction) -> bool:
    """Apakah x bisa ditulis sebagai desimal yang berujung (HITUNG-21)."""
    d = x.denominator
    for f in (2, 5):
        while d % f == 0:
            d //= f
    return d == 1


def tulis_bilangan(x: Fraction) -> str:
    """Bilangan dengan titik ribuan dan koma desimal. Pecahan yang tak
    berujung ditulis a/b."""
    if not berujung(x):
        return f"{x.numerator}/{x.denominator}"
    tanda = "−" if x < 0 else ""
    x = abs(x)
    bulat, sisa = divmod(x.numerator, x.denominator)
    ribuan = f"{bulat:,}".replace(",", ".")
    desimal = ""
    while sisa:
        sisa *= 10
        d, sisa = divmod(sisa, x.denominator)
        desimal += str(d)
    return tanda + ribuan + ("," + desimal if desimal else "")


_ANGKA = re.compile(r"^(−)?(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?(%)?$")


def bilangan(teks: str) -> Fraction:
    """Membaca bilangan menurut lampiran A §2.3: `1.234,5`, `5%`, `−3`."""
    m = _ANGKA.match(teks.strip())
    if not m:
        raise KesalahanTulisan(f"bukan angka menurut tata tulis: {teks!r}")
    negatif, bulat, desimal, persen = m.groups()
    x = Fraction(int(bulat.replace(".", "")))
    if desimal:
        x += Fraction(int(desimal), 10 ** len(desimal))
    if persen:
        x /= 100
    return -x if negatif else x


def angka(teks: str) -> Angka:
    """Membaca angka bersatuan: `150.000 IDR`, `50.000 IDR/hari`, `0,8`."""
    bagian = teks.strip().split(maxsplit=1)
    nilai = bilangan(bagian[0])
    if len(bagian) == 1:
        return Angka(nilai)
    if bagian[0].endswith("%"):
        raise KesalahanTulisan(f"persen tidak bersatuan: {teks!r}")
    return Angka(nilai, satuan(bagian[1]))


# --- Waktu ------------------------------------------------------------------

Tanggal = dt.date
Saat = dt.datetime

_BULAN = {
    "januari": 1, "jan": 1, "februari": 2, "feb": 2, "maret": 3, "mar": 3,
    "april": 4, "apr": 4, "mei": 5, "juni": 6, "jun": 6, "juli": 7, "jul": 7,
    "agustus": 8, "agu": 8, "september": 9, "sep": 9, "oktober": 10,
    "okt": 10, "november": 11, "nov": 11, "desember": 12, "des": 12,
}

NAMA_BULAN = frozenset(_BULAN)

# Lampiran A §2.4 [sementara]
_ZONA_BERNAMA = {"WIB": 7 * 60, "WITA": 8 * 60, "WIT": 9 * 60, "UTC": 0}
_ZONA_SELISIH = re.compile(r"^UTC([+−])(\d{1,2})(?:\.(\d{2}))?$")


def zona(teks: str) -> dt.timezone:
    """Membaca zona waktu: `WIB`, `UTC`, `UTC+7`, `UTC+5.30`, `UTC−3`."""
    if teks in _ZONA_BERNAMA:
        menit = _ZONA_BERNAMA[teks]
    else:
        m = _ZONA_SELISIH.match(teks)
        if not m:
            raise KesalahanTulisan(f"zona waktu tidak dikenal: {teks}")
        menit = int(m.group(2)) * 60 + int(m.group(3) or 0)
        if m.group(1) == "−":
            menit = -menit
    return dt.timezone(dt.timedelta(minutes=menit), teks)


UTC = zona("UTC")

_WAKTU = re.compile(
    r"^(\d{1,2}) ([A-Za-z]+) (\d{4})"
    r"(?: (\d{2})\.(\d{2})(?:\.(\d{2}))?(?: (\S+))?)?$")


def waktu(teks: str, zona_baku: dt.timezone | None = None) -> Tanggal | Saat:
    """Membaca tanggal atau saat: `6 Okt 2026`, `6 Okt 2026 09.00 WIB`.

    Saat tanpa zona hanya boleh di dalam contoh, dan dibaca menurut zona
    waktu baku contoh itu (TULIS-7).
    """
    m = _WAKTU.match(teks.strip())
    if not m or m.group(2).lower() not in _BULAN:
        raise KesalahanTulisan(f"bukan tanggal atau saat: {teks!r}")
    hari, bulan, tahun, jam, menit, detik, nama_zona = m.groups()
    tanggal = dt.date(int(tahun), _BULAN[bulan.lower()], int(hari))
    if jam is None:
        return tanggal
    if nama_zona:
        tz = zona(nama_zona)
    elif zona_baku is not None:
        tz = zona_baku
    else:
        raise KesalahanTulisan(f"saat tanpa zona waktu: {teks!r}")
    return dt.datetime.combine(
        tanggal, dt.time(int(jam), int(menit), int(detik or 0)), tz)


def adalah_waktu(x: object) -> bool:
    return isinstance(x, dt.date)


def ke_saat(t: Tanggal | Saat, zona_baku: dt.timezone) -> Saat:
    """Tanggal dibaca sebagai awal hari menurut zona waktu baku (NILAI-10)."""
    if isinstance(t, dt.datetime):
        return t
    return dt.datetime.combine(t, dt.time(0), zona_baku)


@dataclass(frozen=True)
class Rentang:
    """Dari `mulai` sampai sebelum `selesai` (HITUNG-26)."""

    mulai: Tanggal | Saat
    selesai: Tanggal | Saat


# --- Nilai lain -------------------------------------------------------------

@dataclass(frozen=True)
class Teks:
    isi: str
    bahasa: str | None = None


@dataclass(frozen=True)
class Pilihan:
    """Satu pilihan dari sebuah daftar pilihan, ditunjuk dengan alamatnya."""

    alamat: str


@dataclass(frozen=True)
class Hal:
    """Sebuah hal. Disebut dengan identitasnya; nama setempat hanya untuk
    dibaca manusia di contoh."""

    identitas: str
    nama: str | None = None

    def __eq__(self, lain: object) -> bool:
        return isinstance(lain, Hal) and lain.identitas == self.identitas

    def __hash__(self) -> int:
        return hash(self.identitas)

    def __repr__(self) -> str:
        return self.nama or self.identitas


class Rekaman:
    """Nilai antara berisi bagian-bagian bernama (06 §2.6)."""

    __slots__ = ("_bagian",)

    def __init__(self, bagian: dict[str, object]):
        self._bagian = dict(bagian)

    def baca(self, nama: str) -> object:
        if nama not in self._bagian:
            raise KesalahanTulisan(f"rekaman tidak punya bagian {nama!r}")
        return self._bagian[nama]

    def nama_bagian(self) -> frozenset[str]:
        return frozenset(self._bagian)

    def ganti(self, nama: str, nilai: object) -> Rekaman:
        self.baca(nama)
        baru = dict(self._bagian)
        baru[nama] = nilai
        return Rekaman(baru)

    def __repr__(self) -> str:
        isi = ", ".join(f"{k}: {v}" for k, v in self._bagian.items())
        return "{" + isi + "}"


@dataclass(frozen=True)
class Kumpulan:
    """Nilai antara berisi anggota-anggota (06 §2.6). Kumpulan dari `semua`
    dan `kelompokkan` tidak berurutan."""

    anggota: tuple
    berurutan: bool

    def __len__(self) -> int:
        return len(self.anggota)
