"""Operasi atas nilai, menurut bentuk/06-aturan-hitung.md §2.5 sampai §2.9.

Di sini hanya bagian operasi yang tidak membaca fakta. Operasi yang membaca
fakta atau memakai pengikat (`semua`, `pada`, `riwayat`, `sebelum`, `tiap`,
`lipat`, …) dijalankan oleh penilai, yang memakai fungsi-fungsi di sini untuk
bagian hitungnya.

Fungsi yang membandingkan tanggal dengan saat menerima `zona_baku`, karena
tanggal dibaca sebagai awal hari menurut zona itu (NILAI-10).
"""

from __future__ import annotations

import calendar
import datetime as dt
import functools
import math
from fractions import Fraction
from typing import Callable, Sequence

from .nilai import (
    KOSONG, Angka, BelumDiatur, Hal, KesalahanTulisan, Kumpulan,
    Pilihan, Rekaman, Rentang, Satuan, Teks, TidakDapatDihitung,
    adalah_waktu, kelompok_kode, ke_saat,
)

Zona = dt.timezone


# --- Pemeriksaan bersama ----------------------------------------------------

def _jenis(x: object) -> str:
    if isinstance(x, bool):
        return "ya/tidak"
    if isinstance(x, dt.datetime):
        return "saat"
    if isinstance(x, dt.date):
        return "tanggal"
    return {Angka: "angka", Teks: "teks", Pilihan: "pilihan", Hal: "hal",
            Rekaman: "rekaman", Kumpulan: "kumpulan",
            Rentang: "rentang"}.get(type(x), type(x).__name__)


def isi(x: object, untuk: str) -> object:
    """Kosong yang dipakai untuk menghitung menjadi tidak dapat dihitung
    (06 §2.9)."""
    if x is KOSONG:
        raise TidakDapatDihitung("nilai kosong", f"nilai kosong dipakai untuk {untuk}")
    return x


def _angka(x: object, untuk: str) -> Angka:
    x = isi(x, untuk)
    if not isinstance(x, Angka):
        raise KesalahanTulisan(f"{untuk} memerlukan angka, bukan {_jenis(x)}")
    return x


def ya_tidak(x: object, untuk: str) -> bool:
    x = isi(x, untuk)
    if not isinstance(x, bool):
        raise KesalahanTulisan(f"{untuk} memerlukan ya/tidak, bukan {_jenis(x)}")
    return x


def _kumpulan(x: object, untuk: str) -> Kumpulan:
    x = isi(x, untuk)
    if not isinstance(x, Kumpulan):
        raise KesalahanTulisan(f"{untuk} memerlukan kumpulan, bukan {_jenis(x)}")
    return x


def _samakan(a: Angka, b: Angka, untuk: str) -> tuple[Angka, Angka]:
    """Kedua sisi wajib bersatuan sama (HITUNG-24). Nol tanpa satuan
    mengikuti satuan sisi lain (06 §2.8)."""
    if a.satuan == b.satuan:
        return a, b
    if a.satuan.murni and a.nilai == 0:
        return Angka(0, b.satuan), b
    if b.satuan.murni and b.nilai == 0:
        return a, Angka(0, a.satuan)
    raise TidakDapatDihitung("satuan tidak cocok", f"{untuk}: {a} dan {b}")


def _seragam(a, b, zona_baku: Zona):
    """Tanggal dan saat yang dibandingkan: tanggal dibaca sebagai saat."""
    if isinstance(a, dt.datetime) != isinstance(b, dt.datetime):
        return ke_saat(a, zona_baku), ke_saat(b, zona_baku)
    return a, b


def _bandingkan(a: object, b: object, zona_baku: Zona) -> int:
    a = isi(a, "perbandingan")
    b = isi(b, "perbandingan")
    if isinstance(a, Angka) and isinstance(b, Angka):
        a, b = _samakan(a, b, "perbandingan")
        a, b = a.nilai, b.nilai
    elif adalah_waktu(a) and adalah_waktu(b):
        a, b = _seragam(a, b, zona_baku)
    else:
        raise KesalahanTulisan(
            f"{_jenis(a)} dan {_jenis(b)} tidak bisa diurutkan")
    return (a > b) - (a < b)


# --- Hitung -----------------------------------------------------------------

def tambah(a: object, b: object, zona_baku: Zona) -> object:
    a = isi(a, "+")
    if adalah_waktu(a):
        return geser(a, _angka(b, "+"), 1)
    a, b = _samakan(_angka(a, "+"), _angka(b, "+"), "+")
    return Angka(a.nilai + b.nilai, a.satuan)


def kurang(a: object, b: object, zona_baku: Zona) -> object:
    a = isi(a, "−")
    if adalah_waktu(a):
        if adalah_waktu(isi(b, "−")):
            raise KesalahanTulisan(
                "jarak dua waktu ditulis dengan selisih(a, b, satuan)")
        return geser(a, _angka(b, "−"), -1)
    a, b = _samakan(_angka(a, "−"), _angka(b, "−"), "−")
    return Angka(a.nilai - b.nilai, a.satuan)


def negatif(a: object) -> Angka:
    a = _angka(a, "−")
    return Angka(-a.nilai, a.satuan)


def kali(a: object, b: object) -> Angka:
    a, b = _angka(a, "×"), _angka(b, "×")
    return Angka(a.nilai * b.nilai, a.satuan.kali(b.satuan))


def bagi(a: object, b: object) -> Angka:
    a, b = _angka(a, "÷"), _angka(b, "÷")
    if b.nilai == 0:
        raise TidakDapatDihitung("bagi nol", f"{a} ÷ {b}")
    return Angka(a.nilai / b.nilai, a.satuan.bagi(b.satuan))


def pangkat(a: object, n: object, ke: object = None) -> Angka:
    a, n = _angka(a, "pangkat"), _angka(n, "pangkat")
    if not n.satuan.murni:
        raise KesalahanTulisan(f"pangkat bersatuan: {n}")
    if n.nilai.denominator == 1:
        e = int(n.nilai)
        if a.nilai == 0 and e < 0:
            raise TidakDapatDihitung("bagi nol", f"pangkat({a}, {n})")
        return Angka(a.nilai ** e, a.satuan.pangkat(e))
    if ke is None:  # HITUNG-22
        raise KesalahanTulisan("pangkat yang bukan bilangan bulat wajib menyebut ke:")
    ke = _angka(ke, "pangkat")
    if not a.satuan.murni:
        raise BelumDiatur(f"pangkat yang bukan bilangan bulat untuk angka bersatuan {a}")
    if a.nilai < 0:
        raise BelumDiatur(f"pangkat yang bukan bilangan bulat untuk angka negatif {a}")
    if not ke.satuan.murni:
        raise TidakDapatDihitung("satuan tidak cocok", f"pangkat({a}, {n}, ke: {ke})")
    if ke.nilai <= 0:
        raise KesalahanTulisan(f"kelipatan pembulatan harus lebih dari nol: {ke}")
    if a.nilai == 0:
        if n.nilai < 0:
            raise TidakDapatDihitung("bagi nol", f"pangkat({a}, {n})")
        return Angka(0)
    return Angka(_akar_dibulatkan(a.nilai, n.nilai, ke.nilai) * ke.nilai)


def _akar_dibulatkan(a: Fraction, n: Fraction, ke: Fraction) -> int:
    """a^n ÷ ke, dibulatkan biasa ke bilangan bulat, dihitung persis
    (HITUNG-22). Untuk a > 0 dan n = p/q, hasilnya bilangan bulat
    m terbesar dengan m = 0 atau ((m − ½) × ke)^q ≤ a^p."""
    p, q = n.numerator, n.denominator
    batas = a ** p

    def cukup(m: int) -> bool:
        return m == 0 or ((m - Fraction(1, 2)) * ke) ** q <= batas

    rendah, tinggi = 0, 1
    while cukup(tinggi):
        rendah, tinggi = tinggi, tinggi * 2
    while tinggi - rendah > 1:
        tengah = (rendah + tinggi) // 2
        if cukup(tengah):
            rendah = tengah
        else:
            tinggi = tengah
    return rendah


CARA_BULATKAN = ("biasa", "ke_atas", "ke_bawah")


def bulatkan(n: object, ke: object, cara: str) -> Angka:
    """Membulatkan ke kelipatan `ke` (06 §2.5, HITUNG-22).

    `biasa`: setengah menjauhi nol. `ke_atas` ke bilangan yang lebih besar
    dan `ke_bawah` ke yang lebih kecil, juga untuk angka negatif (HITUNG-22).
    """
    if cara not in CARA_BULATKAN:
        raise KesalahanTulisan(f"cara bulatkan tidak dikenal: {cara}")
    n, ke = _samakan(_angka(n, "bulatkan"), _angka(ke, "bulatkan"), "bulatkan")
    if ke.nilai <= 0:
        raise KesalahanTulisan(f"kelipatan pembulatan harus lebih dari nol: {ke}")
    k = n.nilai / ke.nilai
    if cara == "biasa":
        bulat = math.floor(abs(k) + Fraction(1, 2)) * (1 if k >= 0 else -1)
    elif cara == "ke_atas":
        bulat = math.ceil(k)
    else:
        bulat = math.floor(k)
    return Angka(bulat * ke.nilai, ke.satuan)


CARA_SISA = ("terbesar", "ke_awal", "ke_akhir")


def bagi_habis(total: object, bobot: Sequence[object], ke: object,
               sisa: str) -> list[Angka]:
    """Membagi `total` menurut `bobot`, dengan jumlah bagian tepat sama
    dengan total (06 §2.8, HITUNG-23).

    Bagian ke-i untuk bobot ke-i. Seri pada cara `terbesar` dipecah menurut
    urutan bobot, yang mengikuti urutan kumpulan atau pemecah seri (06 §2.6).
    """
    if sisa not in CARA_SISA:
        raise KesalahanTulisan(f"cara sisa tidak dikenal: {sisa}")
    total, ke = _samakan(_angka(total, "bagi_habis"), _angka(ke, "bagi_habis"),
                         "bagi_habis")
    if ke.nilai <= 0:
        raise KesalahanTulisan(f"kelipatan bagi_habis harus lebih dari nol: {ke}")
    bobot = [_angka(w, "bobot") for w in bobot]
    for w in bobot[1:]:
        _samakan(bobot[0], w, "bobot")
    if any(w.nilai < 0 for w in bobot):
        raise TidakDapatDihitung("bobot tidak sah", "ada bobot negatif")
    jumlah_bobot = sum((w.nilai for w in bobot), Fraction(0))
    if jumlah_bobot == 0:
        raise TidakDapatDihitung("bobot tidak sah", "jumlah bobot nol")

    tanda = -1 if total.nilai < 0 else 1
    satuan_ke = abs(total.nilai) / ke.nilai
    if satuan_ke.denominator != 1:  # HITUNG-23
        raise TidakDapatDihitung("perlu dibulatkan", f"total {total} bukan kelipatan {ke}")
    tepat = [satuan_ke * w.nilai / jumlah_bobot for w in bobot]
    dasar = [math.floor(x) for x in tepat]
    lebih = int(satuan_ke) - sum(dasar)
    if sisa == "terbesar":
        urut = sorted(range(len(tepat)), key=lambda i: (-(tepat[i] - dasar[i]), i))
        for i in urut[:lebih]:
            dasar[i] += 1
    elif sisa == "ke_awal":
        dasar[0] += lebih
    else:
        dasar[-1] += lebih
    return [Angka(tanda * d * ke.nilai, total.satuan) for d in dasar]


# --- Pilih ------------------------------------------------------------------

def sama(a: object, b: object, zona_baku: Zona) -> bool:
    """`=` untuk semua jenis nilai, termasuk rekaman dan kumpulan (06 §2.5).

    Bila salah satu kumpulan tidak berurutan, keduanya sama bila anggotanya
    sama, tanpa melihat urutan, dengan banyak kemunculan yang sama (06 §2.5).
    """
    a = isi(a, "perbandingan")
    b = isi(b, "perbandingan")
    if isinstance(a, Angka) and isinstance(b, Angka):
        a, b = _samakan(a, b, "=")
        return a.nilai == b.nilai
    if adalah_waktu(a) and adalah_waktu(b):
        a, b = _seragam(a, b, zona_baku)
        return a == b
    if isinstance(a, Rekaman) and isinstance(b, Rekaman):
        return (a.nama_bagian() == b.nama_bagian()
                and all(sama(a.baca(n), b.baca(n), zona_baku)
                        for n in sorted(a.nama_bagian())))
    if isinstance(a, Kumpulan) and isinstance(b, Kumpulan):
        if len(a) != len(b):
            return False
        if a.berurutan and b.berurutan:
            return all(sama(x, y, zona_baku) for x, y in zip(a.anggota, b.anggota))
        sisa = list(b.anggota)
        for x in a.anggota:
            i = next((i for i, y in enumerate(sisa) if sama(x, y, zona_baku)), None)
            if i is None:
                return False
            del sisa[i]
        return True
    if isinstance(a, Rentang) and isinstance(b, Rentang):
        return (sama(a.mulai, b.mulai, zona_baku)
                and sama(a.selesai, b.selesai, zona_baku))
    if type(a) is type(b) and isinstance(a, (bool, Teks, Pilihan, Hal)):
        return a == b
    raise KesalahanTulisan(f"membandingkan {_jenis(a)} dengan {_jenis(b)}")


def banding(op: str, a: object, b: object, zona_baku: Zona) -> bool:
    if op == "=":
        return sama(a, b, zona_baku)
    if op == "≠":
        return not sama(a, b, zona_baku)
    c = _bandingkan(a, b, zona_baku)
    return {"<": c < 0, "≤": c <= 0, ">": c > 0, "≥": c >= 0}[op]


def dalam(x: object, y: object, zona_baku: Zona) -> bool:
    """`t dalam r` untuk rentang, `x dalam k` untuk kumpulan."""
    y = isi(y, "dalam")
    if isinstance(y, Rentang):
        t = isi(x, "dalam")
        if not adalah_waktu(t):
            raise KesalahanTulisan(f"{_jenis(t)} dalam rentang")
        mulai, t2 = _seragam(y.mulai, t, zona_baku)
        selesai, t3 = _seragam(y.selesai, t, zona_baku)
        return mulai <= t2 and t3 < selesai
    if isinstance(y, Kumpulan):
        return any(sama(x, m, zona_baku) for m in y.anggota)
    raise KesalahanTulisan(f"dalam memerlukan rentang atau kumpulan, bukan {_jenis(y)}")


def bukan(x: object) -> bool:
    return not ya_tidak(x, "bukan")


def ada(x: object) -> bool:
    return x is not KOSONG


# --- Kumpulkan dan ringkas --------------------------------------------------

def satu(k: object) -> object:
    k = _kumpulan(k, "satu")
    if len(k) != 1:
        raise TidakDapatDihitung("bukan satu", f"kumpulan berisi {len(k)} anggota")
    return k.anggota[0]


def banyaknya(k: object) -> Angka:
    return Angka(len(_kumpulan(k, "banyaknya")))


def jumlah(nilai: Sequence[object]) -> Angka:
    """Kumpulan kosong: 0 (06 §2.5)."""
    total = Angka(0)
    for x in nilai:
        total, x = _samakan(total, _angka(x, "jumlah"), "jumlah")
        total = Angka(total.nilai + x.nilai, total.satuan)
    return total


def _tidak_kosong(nilai: Sequence[object], untuk: str) -> None:
    if not nilai:
        raise TidakDapatDihitung("kumpulan kosong", f"{untuk} atas kumpulan kosong")


def terkecil(nilai: Sequence[object], zona_baku: Zona) -> object:
    _tidak_kosong(nilai, "terkecil")
    hasil = isi(nilai[0], "terkecil")
    for x in nilai[1:]:
        if _bandingkan(x, hasil, zona_baku) < 0:
            hasil = x
    return hasil


def terbesar(nilai: Sequence[object], zona_baku: Zona) -> object:
    _tidak_kosong(nilai, "terbesar")
    hasil = isi(nilai[0], "terbesar")
    for x in nilai[1:]:
        if _bandingkan(x, hasil, zona_baku) > 0:
            hasil = x
    return hasil


def rata(nilai: Sequence[object]) -> Angka:
    _tidak_kosong(nilai, "rata")
    return bagi(jumlah(nilai), Angka(len(nilai)))


def _diurutkan(nilai: Sequence[object], zona_baku: Zona) -> list[object]:
    return sorted(nilai, key=functools.cmp_to_key(
        lambda a, b: _bandingkan(a, b, zona_baku)))


def median(nilai: Sequence[object], zona_baku: Zona) -> object:
    """Bila banyaknya genap, rata-rata dua nilai tengah (06 §2.5). Hanya
    untuk angka (06 §2.5)."""
    nilai = [_angka(x, "median") for x in nilai]
    _tidak_kosong(nilai, "median")
    urut = _diurutkan(nilai, zona_baku)
    n = len(urut)
    if n % 2:
        return urut[n // 2]
    return bagi(tambah(urut[n // 2 - 1], urut[n // 2], zona_baku), Angka(2))


def persentil(nilai: Sequence[object], p: object, zona_baku: Zona) -> object:
    """Peringkat terdekat: anggota ke-⌈p × banyaknya⌉ (06 §2.5).

    `p` wajib angka tetap, sehingga sudah diperiksa pembaca sebelum aturan
    dibekukan (HITUNG-50). Pemeriksaan di sini untuk pemanggilan
    langsung.
    """
    p = _angka(p, "persentil")
    if not p.satuan.murni:
        raise KesalahanTulisan(f"p bersatuan: {p}")
    if not 0 < p.nilai <= 1:
        raise KesalahanTulisan(f"persentil dengan p = {p}, di luar 0 < p ≤ 1")
    _tidak_kosong(nilai, "persentil")
    urut = _diurutkan(nilai, zona_baku)
    return urut[math.ceil(p.nilai * len(urut)) - 1]


def semua_benar(nilai: Sequence[object]) -> bool:
    """Kumpulan kosong: ya."""
    return all([ya_tidak(x, "semua_benar") for x in nilai])


def ada_yang(nilai: Sequence[object]) -> bool:
    """Kumpulan kosong: tidak."""
    return any([ya_tidak(x, "ada_yang") for x in nilai])


def kelompokkan(pasangan: Sequence[tuple[object, object]], berurutan: bool,
                zona_baku: Zona) -> Kumpulan:
    """Kumpulan kelompok `{kunci, anggota}`, tidak berurutan (06 §2.5).

    Anggota setiap kelompok mengikuti urutan kumpulan asalnya.
    """
    kelompok: list[tuple[object, list[object]]] = []
    for anggota, kunci in pasangan:
        for k, isi_kelompok in kelompok:
            if sama(k, kunci, zona_baku):
                isi_kelompok.append(anggota)
                break
        else:
            isi(kunci, "kelompokkan")
            kelompok.append((kunci, [anggota]))
    return Kumpulan(tuple(
        Rekaman({"kunci": k, "anggota": Kumpulan(tuple(a), berurutan)})
        for k, a in kelompok), False)


def gabung(bagian: Sequence[object], berurutan: bool) -> Kumpulan:
    anggota: list[object] = []
    for k in bagian:
        anggota.extend(_kumpulan(k, "gabung").anggota)
    return Kumpulan(tuple(anggota), berurutan)


def urutkan(pasangan: Sequence[tuple[object, object]], berurutan: bool,
            seri: Callable[[object], tuple | None],
            zona_baku: Zona) -> list[object]:
    """Urutan untuk `lipat`: menurut kunci, lalu pemecah seri (06 §2.6,
    HITUNG-18).

    `seri` memberi kunci pemecah seri sebuah hal, atau None untuk anggota
    yang bukan hal. Anggota bukan hal yang seri hanya bisa dipecah bila
    kumpulannya berurutan, yaitu menurut urutan asalnya; bila tidak, urutan
    tidak tentu (06 §2.6, HITUNG-18).
    """
    berindeks = list(enumerate(pasangan))

    def bandingkan(p, q) -> int:
        c = _bandingkan(p[1][1], q[1][1], zona_baku)
        if c:
            return c
        sp, sq = seri(p[1][0]), seri(q[1][0])
        if sp is not None and sq is not None:
            return (sp > sq) - (sp < sq)
        if berurutan:
            return p[0] - q[0]
        raise TidakDapatDihitung(
            "urutan tidak tentu",
            f"{p[1][0]} dan {q[1][0]} seri, bukan hal, di kumpulan yang tidak berurutan")

    return [p[1][0] for p in sorted(berindeks, key=functools.cmp_to_key(bandingkan))]


# --- Waktu ------------------------------------------------------------------

def tambah_bulan(t: dt.date, n: int) -> dt.date:
    """Tanggal yang sama n bulan kemudian; bila tidak ada, hari terakhir
    bulan itu (06 §2.7)."""
    tahun, bulan = divmod(t.month - 1 + n, 12)
    tahun += t.year
    bulan += 1
    return dt.date(tahun, bulan, min(t.day, calendar.monthrange(tahun, bulan)[1]))


def _kode_waktu(s: Satuan, untuk: str) -> tuple[str, Fraction]:
    if len(s.unsur) != 1 or s.unsur[0][1] != 1:
        raise TidakDapatDihitung("satuan tidak cocok", f"{untuk} dengan satuan {s}")
    kelompok, faktor = kelompok_kode(s.unsur[0][0])
    if kelompok not in ("waktu", "kalender"):
        raise TidakDapatDihitung("satuan tidak cocok", f"{untuk} dengan satuan {s}")
    return kelompok, faktor


def geser(t: dt.date, lama: Angka, tanda: int) -> dt.date:
    """Tanggal atau saat digeser sejauh `lama` (06 §2.5 dan §2.7).

    Bulan dan tahun hanya untuk tanggal, dan tanggal hanya digeser dengan
    hari utuh, minggu, bulan, atau tahun (HITUNG-53).
    """
    kelompok, faktor = _kode_waktu(lama.satuan, "menggeser waktu")
    besar = lama.nilai * faktor * tanda
    if kelompok == "kalender":
        if isinstance(t, dt.datetime):
            raise TidakDapatDihitung("satuan tidak cocok", f"saat {t} digeser {lama}")
        if besar.denominator != 1:
            raise TidakDapatDihitung("satuan tidak cocok", f"tanggal digeser {lama}, bukan bulan utuh")
        return tambah_bulan(t, int(besar))
    if isinstance(t, dt.datetime):
        mikro = besar * 10 ** 6
        if mikro.denominator != 1:
            raise NotImplementedError("batas penghitung acuan: lebih halus dari mikrodetik")
        return t + dt.timedelta(microseconds=int(mikro))
    hari = besar / 86400
    if hari.denominator != 1:
        raise TidakDapatDihitung("satuan tidak cocok", f"tanggal digeser {lama}, bukan hari utuh")
    return t + dt.timedelta(days=int(hari))


def _bulan_utuh(a: dt.date, b: dt.date) -> int:
    if b < a:
        return -_bulan_utuh(b, a)
    n = (b.year - a.year) * 12 + b.month - a.month
    while tambah_bulan(a, n) > b:
        n -= 1
    return n


def selisih(a: object, b: object, s: Satuan, zona_baku: Zona) -> Angka:
    """Lama dari a ke b. Hari, jam, menit, dan detik dihitung persis; bulan
    dan tahun dihitung dari bulan kalender yang utuh (06 §2.7), hanya antara
    dua tanggal (HITUNG-53)."""
    a, b = isi(a, "selisih"), isi(b, "selisih")
    if not (adalah_waktu(a) and adalah_waktu(b)):
        raise KesalahanTulisan(f"selisih antara {_jenis(a)} dan {_jenis(b)}")
    kelompok, faktor = _kode_waktu(s, "selisih")
    a, b = _seragam(a, b, zona_baku)
    if kelompok == "kalender":
        if isinstance(a, dt.datetime):
            raise TidakDapatDihitung("satuan tidak cocok", f"selisih dua saat dalam {s}")
        return Angka(int(Fraction(_bulan_utuh(a, b)) / faktor), s)
    jarak = b - a
    detik = (Fraction(jarak.days * 86400 + jarak.seconds)
             + Fraction(jarak.microseconds, 10 ** 6))
    return Angka(detik / faktor, s)


def rentang(a: object, b: object, zona_baku: Zona) -> Rentang:
    a, b = isi(a, "rentang"), isi(b, "rentang")
    if not (adalah_waktu(a) and adalah_waktu(b)):
        raise KesalahanTulisan(f"rentang dari {_jenis(a)} ke {_jenis(b)}")
    a, b = _seragam(a, b, zona_baku)
    if b < a:  # 06 §2.5
        raise TidakDapatDihitung("waktu terbalik", f"rentang dari {a} sampai sebelum {b}")
    return Rentang(a, b)


def _rentang(r: object, untuk: str) -> Rentang:
    r = isi(r, untuk)
    if not isinstance(r, Rentang):
        raise KesalahanTulisan(f"{untuk} memerlukan rentang, bukan {_jenis(r)}")
    return r


def lama(r: object, s: Satuan, zona_baku: Zona) -> Angka:
    r = _rentang(r, "lama")
    return selisih(r.mulai, r.selesai, s, zona_baku)


def irisan(r1: object, r2: object, zona_baku: Zona) -> object:
    """Bagian yang sama dari dua rentang; kosong bila tidak beririsan."""
    r1, r2 = _rentang(r1, "irisan"), _rentang(r2, "irisan")
    titik = [r1.mulai, r1.selesai, r2.mulai, r2.selesai]
    if any(isinstance(t, dt.datetime) for t in titik):
        titik = [ke_saat(t, zona_baku) for t in titik]
    mulai, selesai = max(titik[0], titik[2]), min(titik[1], titik[3])
    return Rentang(mulai, selesai) if mulai < selesai else KOSONG


def deret(r: object, langkah: object, zona_baku: Zona) -> Kumpulan:
    """Rentang dipotong menjadi rentang-rentang berurutan sepanjang
    `langkah`. Potongan terakhir berhenti di akhir rentang.

    Potongan ke-k dihitung dari awal rentang, bukan dari potongan
    sebelumnya, supaya pergeseran akhir bulan tidak menumpuk.
    """
    r = _rentang(r, "deret")
    langkah = _angka(langkah, "deret")
    if langkah.nilai <= 0:
        raise KesalahanTulisan(f"langkah deret harus lebih dari nol: {langkah}")

    def titik(k: int):
        return geser(r.mulai, Angka(langkah.nilai * k, langkah.satuan), 1)

    potongan = []
    k = 0
    while (awal := titik(k)) < r.selesai:
        potongan.append(Rentang(awal, min(titik(k + 1), r.selesai)))
        k += 1
    return Kumpulan(tuple(potongan), True)


# --- Satuan -----------------------------------------------------------------

def _pisah(s: Satuan) -> tuple[dict[str, int], dict[str, int]]:
    uang, lain = {}, {}
    for kode, p in s.unsur:
        (uang if kelompok_kode(kode)[0].startswith("uang:") else lain)[kode] = p
    return uang, lain


def _dimensi_dan_faktor(unsur: dict[str, int]) -> tuple[dict[str, int], Fraction]:
    dimensi: dict[str, int] = {}
    faktor = Fraction(1)
    for kode, p in unsur.items():
        kelompok, f = kelompok_kode(kode)
        dimensi[kelompok] = dimensi.get(kelompok, 0) + p
        faktor *= f ** p
    return {k: p for k, p in dimensi.items() if p}, faktor


def ubah(n: object, ke: Satuan,
         kurs: Callable[[], object] | None = None) -> Angka:
    """Mengubah satuan (06 §2.5).

    `kurs` hanya dihitung bila mata uangnya berbeda, sehingga `ubah` dari
    IDR ke IDR tidak pernah membaca kurs.
    """
    n = _angka(n, "ubah")
    if n.satuan == ke:
        return n
    uang_asal, lain_asal = _pisah(n.satuan)
    uang_tujuan, lain_tujuan = _pisah(ke)
    dimensi_asal, faktor_asal = _dimensi_dan_faktor(lain_asal)
    dimensi_tujuan, faktor_tujuan = _dimensi_dan_faktor(lain_tujuan)
    if dimensi_asal != dimensi_tujuan:
        raise TidakDapatDihitung("satuan tidak cocok", f"{n} tidak bisa diubah ke {ke}")
    nilai = n.nilai * faktor_asal / faktor_tujuan
    if uang_asal != uang_tujuan:
        if (len(uang_asal) != 1 or len(uang_tujuan) != 1
                or list(uang_asal.values()) != list(uang_tujuan.values())):
            raise TidakDapatDihitung("satuan tidak cocok", f"{n} tidak bisa diubah ke {ke}")
        if kurs is None:
            raise TidakDapatDihitung(
                "satuan tidak cocok", f"mengubah {n} ke {ke} memerlukan kurs")
        (asal, p), = uang_asal.items()
        (tujuan, _), = uang_tujuan.items()
        k = _angka(kurs(), "kurs")
        if not (k.satuan.murni or k.satuan == Satuan.dari({tujuan: 1, asal: -1})):
            raise TidakDapatDihitung("satuan tidak cocok", f"kurs {k} untuk {asal} ke {tujuan}")
        if k.nilai == 0 and p < 0:
            raise TidakDapatDihitung("bagi nol", f"kurs {k}")
        nilai *= k.nilai ** p
    return Angka(nilai, ke)


# Pilihan dari daftar kode satuan (06 §2.5; keputusan 0043). Alamat daftar
# kodenya ditetapkan bersama isi/daftar-kode; sementara ini memakai tanda.
DAFTAR_SATUAN = "‹daftar-kode›/satuan"


def satuan_sebagai_pilihan(s: Satuan) -> Pilihan:
    if len(s.unsur) != 1 or s.unsur[0][1] != 1:
        raise BelumDiatur(f"satuan majemuk {s} sebagai pilihan")
    return Pilihan(f"{DAFTAR_SATUAN}/{s.unsur[0][0]}")


def satuan(n: object) -> Pilihan:
    """`satuan(n)`: satuan sebuah angka, sebagai pilihan."""
    n = _angka(n, "satuan")
    if n.satuan.murni:
        raise BelumDiatur(f"satuan dari bilangan murni {n}")
    return satuan_sebagai_pilihan(n.satuan)


# --- Nilai antara -----------------------------------------------------------

def tambah_akhir(k: object, x: object) -> Kumpulan:
    k = _kumpulan(k, "tambah_akhir")
    if not k.berurutan:
        raise KesalahanTulisan("tambah_akhir memerlukan kumpulan berurutan")
    return Kumpulan(k.anggota + (x,), True)


def dengan(r: object, nama: str, nilai: object) -> Rekaman:
    r = isi(r, "dengan")
    if not isinstance(r, Rekaman):
        raise KesalahanTulisan(f"dengan memerlukan rekaman, bukan {_jenis(r)}")
    return r.ganti(nama, nilai)


def bagian(x: object, nama: str) -> object:
    """`r.a` untuk rekaman dan `r.mulai`, `r.selesai` untuk rentang. Membaca
    bagian dari kosong menghasilkan kosong, seperti rujukan yang kosong."""
    if x is KOSONG:
        return KOSONG
    if isinstance(x, Rekaman):
        return x.baca(nama)
    if isinstance(x, Rentang) and nama in ("mulai", "selesai"):
        return getattr(x, nama)
    raise KesalahanTulisan(f"{_jenis(x)} tidak punya bagian {nama!r}")
