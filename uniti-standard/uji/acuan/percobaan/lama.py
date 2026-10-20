"""Operasi lama yang keluar dari inti di keputusan 0045, disimpan apa adanya.

Bukan bagian program. Disalin dari `program/operasi.py` sebelum program
mengikuti 0045, hanya supaya `inti.py` bisa terus membandingkan bantu di
pustaka hitung dengan operasi yang digantikannya. Rujukan HITUNG-22, 23, dan
50 di bawah menunjuk aturan yang kini dicabut.
"""

from __future__ import annotations

import functools
import math
from fractions import Fraction
from typing import Callable, Sequence

from program.nilai import Angka, KesalahanTulisan, Satuan, TidakDapatDihitung
from program.operasi import (
    Zona, _angka, _bandingkan, _dimensi_dan_faktor, _pisah, _samakan,
    _tidak_kosong, bagi, jumlah, tambah,
)


class _BobotTidakSah(TidakDapatDihitung):
    """Macam alasan lama, yang dihapus di 0045 dari daftar macam alasan."""

    def __init__(self, keterangan: str):
        Exception.__init__(self, f"bobot tidak sah: {keterangan}")
        self.macam, self.keterangan, self.letak = "bobot tidak sah", keterangan, []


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
        raise _BobotTidakSah("ada bobot negatif")
    jumlah_bobot = sum((w.nilai for w in bobot), Fraction(0))
    if jumlah_bobot == 0:
        raise _BobotTidakSah("jumlah bobot nol")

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
