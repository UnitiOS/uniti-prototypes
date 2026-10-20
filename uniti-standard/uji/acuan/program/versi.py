"""Membandingkan dua versi sebuah modul (07 §2.2, 08 §2.7).

Jenis perubahan dihitung dengan membandingkan kedua versi alamat demi alamat
(UBAH-5): tambah, ubah, dan alamat yang hilang (UBAH-6). Usang tidak terlihat
di sini, karena penanda usang adalah pernyataan pemilik di luar versinya
(07 §2.4).

Contoh punya alamat, jadi versi baru memuat contoh versi lama. Contoh yang
berlaku di versi lama dan ditandai diganti di versi baru dijalankan lagi
dengan versi baru; bila gagal, ia dilaporkan sebagai perilaku berubah
(BUKTI-22).

Menjalankan, dari folder uji/acuan:

    python -m program.versi ../../isi/hitung.md kasus/15-perubahan.md contoh/penyusutan@v3 contoh/penyusutan@v4
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field, fields, is_dataclass

from .baca import Aturan, Contoh, Daftar, Isi, Konsep, Modul, Sifat
from .contoh import baca_berkas, jalankan_contoh
from .nilai import KesalahanTulisan
from .susunan import Susunan


@dataclass(frozen=True)
class PerilakuBerubah:
    contoh: str
    lama: str
    baru: str
    alasan: str


@dataclass
class Perbandingan:
    tambah: list[str] = field(default_factory=list)
    ubah: list[str] = field(default_factory=list)
    hilang: list[str] = field(default_factory=list)        # melanggar UBAH-6
    arti_berubah: list[str] = field(default_factory=list)  # melanggar UBAH-7 (04 §2.9)
    jadi_wajib: list[str] = field(default_factory=list)    # dilaporkan tersendiri (04 §2.9)
    pakai: list[str] = field(default_factory=list)
    perilaku_berubah: list[PerilakuBerubah] = field(default_factory=list)


def _nomor(versi: str) -> int:
    m = re.fullmatch(r"v(\d+)", versi)
    if not m:
        raise KesalahanTulisan(f"versi {versi!r} bukan v‹nomor›")
    return int(m.group(1))


def _tanda(x: object) -> object:
    """Isi tulisan tanpa nomor baris, untuk melihat apakah sesuatu berubah."""
    if isinstance(x, Modul):
        return x.nama_lengkap
    if is_dataclass(x) and not isinstance(x, type):
        return (type(x).__name__,) + tuple(
            (f.name, _tanda(getattr(x, f.name))) for f in fields(x)
            if f.name not in ("nomor", "modul"))
    if isinstance(x, (list, tuple)):
        return tuple(_tanda(y) for y in x)
    if isinstance(x, dict):
        return tuple(sorted((k, _tanda(v)) for k, v in x.items()))
    return x


def _berlaku(m: Modul) -> dict[str, dict[str, bool]]:
    """`berlaku untuk` menurut sifatnya, karena hubungan itu milik sifat
    (05 §2.2): sifat → {konsep: wajib}."""
    hasil: dict[str, dict[str, bool]] = {}
    for b in m.berlaku:
        for sifat, wajib in b.sifat:
            hasil.setdefault(sifat, {})[b.konsep] = wajib
    return hasil


def _arti_berubah(lama: Isi, baru: Isi) -> bool:
    """Perubahan yang wajib memakai alamat baru (04 §2.9)."""
    if type(lama) is not type(baru):
        return True
    if isinstance(lama, Sifat):
        a, b = lama.jenis, baru.jenis
        return ((a.jenis, a.ke, a.besaran, a.arah, a.banyak)
                != (b.jenis, b.ke, b.besaran, b.arah, b.banyak)
                or (lama.pribadi is True and baru.pribadi is False))
    if isinstance(lama, Konsep):
        return lama.induk != baru.induk
    if isinstance(lama, Daftar):
        return lama.terbuka and not baru.terbuka
    if isinstance(lama, Aturan) and lama.macam == "hitungan":
        return ((lama.terbuka and not baru.terbuka) or _tanda(lama.hasil) != _tanda(baru.hasil)
                or lama.parameter != baru.parameter)
    return False


def _status(c: Contoh) -> str:
    return next((b.teks() for b in c.bagian if b.kata == "status"), "berlaku")


def bandingkan(susunan: Susunan, lama: Modul, baru: Modul) -> Perbandingan:
    if lama.alamat != baru.alamat:
        raise KesalahanTulisan(f"{lama.nama_lengkap} dan {baru.nama_lengkap} bukan modul yang sama")
    if _nomor(baru.versi) != _nomor(lama.versi) + 1:  # UBAH-2
        raise KesalahanTulisan(f"{baru.nama_lengkap} bukan versi sesudah {lama.nama_lengkap} (UBAH-2)")
    h = Perbandingan()
    a = f"{lama.alamat}/"

    for nama, isi in lama.isi.items():
        if nama not in baru.isi:
            h.hilang.append(a + nama)
        elif _arti_berubah(isi, baru.isi[nama]):
            h.arti_berubah.append(a + nama)
        elif _tanda(isi) != _tanda(baru.isi[nama]):
            h.ubah.append(a + nama)
    h.tambah += [a + nama for nama in baru.isi if nama not in lama.isi]

    bl, bb = _berlaku(lama), _berlaku(baru)
    for sifat in dict.fromkeys(list(bl) + list(bb)):
        x, y = bl.get(sifat, {}), bb.get(sifat, {})
        for konsep in dict.fromkeys(list(x) + list(y)):
            if x.get(konsep) == y.get(konsep):
                continue
            # Sifat atau konsep yang wajib bagi aksi berikutnya (04 §2.9).
            if y.get(konsep) and not x.get(konsep):
                h.jadi_wajib.append(f"{sifat} untuk {konsep}")
            # Sifat baru beserta `berlaku untuk`-nya sudah terhitung tambah.
            if not (konsep not in x and sifat in baru.isi and sifat not in lama.isi):
                h.ubah.append(f"{a}berlaku untuk {konsep}: {sifat}")

    pl, pb = dict(lama.pakai), dict(baru.pakai)
    for alamat in dict.fromkeys(list(pl) + list(pb)):
        if pl.get(alamat) != pb.get(alamat):
            h.pakai.append(f"{alamat}: {pl.get(alamat, '—')} → {pb.get(alamat, '—')}")

    for nama, isi in lama.isi.items():
        sekarang = baru.isi.get(nama)
        if not (isinstance(isi, Contoh) and isinstance(sekarang, Contoh)):
            continue
        if _status(isi) != "berlaku" or _status(sekarang) != "diganti":
            continue
        # Contoh lama, dengan aturan versi baru.
        lap = jalankan_contoh(susunan, Contoh(isi.nama, baru, isi.nomor, bagian=isi.bagian))
        if lap.status == "gagal":
            alasan = next(b.teks() for b in sekarang.bagian if b.kata == "alasan")
            h.perilaku_berubah.append(PerilakuBerubah(isi.alamat, lap.diharapkan, lap.hasil, alasan))
    return h


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1:] if argv is None else argv
    if len(arg) < 3:
        print("pakai: python -m program.versi berkas.md … alamat@vA alamat@vB")
        return 2
    *berkas, x, y = arg
    susunan = baca_berkas(*berkas)
    modul = {m.nama_lengkap: m for m in susunan.semua_modul()}
    h = bandingkan(susunan, modul[x], modul[y])
    for judul, daftar in (("tambah", h.tambah), ("ubah", h.ubah), ("hilang (UBAH-6)", h.hilang),
                          ("arti berubah (UBAH-7)", h.arti_berubah),
                          ("menjadi wajib", h.jadi_wajib), ("modul yang dipakai", h.pakai)):
        for d in daftar:
            print(f"{judul:<22} {d}")
    for p in h.perilaku_berubah:
        print(f"{'perilaku berubah':<22} {p.contoh}: {p.lama} → {p.baru}. Alasan: {p.alasan}")
    return 1 if h.hilang or h.arti_berubah else 0


if __name__ == "__main__":
    sys.exit(main())
