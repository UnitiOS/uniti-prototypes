"""Pemeriksaan bentuk lengkap: kartu yang wajib untuk modul yang akan
dibekukan (lampiran A §2.8).

Yang diperiksa hanya bagian kartu yang wajib. Isi kalimatnya, misalnya
apakah yang termasuk diambil dari dua domain (KONSEP-2), diperiksa dengan
membaca.

Menjalankan:

    python -m program.lengkap ../../isi/hitung.md
"""

from __future__ import annotations

import sys
from pathlib import Path

from .baca import Aturan, Daftar, Isi, Konsep, Modul, Sifat, baca

# Bagian kartu yang wajib, menurut macam isinya, dan aturannya.
_WAJIB: dict[str, tuple[tuple[str, ...], str]] = {
    "konsep": (("label", "arti", "termasuk", "tidak_termasuk"), "KONSEP-1"),
    "sifat": (("label", "arti", "pribadi"), "KONSEP-3"),
    "hitungan": (("label", "arti", "pribadi"), "HITUNG-4"),
    "syarat": (("label", "arti", "pesan"), "HITUNG-37"),
    "daftar": (("label", "arti"), "NILAI-19"),
}


def _macam(isi: Isi) -> str | None:
    if isinstance(isi, Konsep):
        return "konsep"
    if isinstance(isi, Sifat):
        return "sifat"
    if isinstance(isi, Daftar):
        return "daftar"
    if isinstance(isi, Aturan) and isi.macam in ("hitungan", "syarat"):
        return isi.macam
    return None


def periksa(modul: Modul) -> list[str]:
    """Kekurangan bentuk lengkap di sebuah modul; kosong bila lengkap."""
    kurang = []
    for isi in modul.isi.values():
        if isinstance(isi, Aturan) and isi.ringkas:
            kurang.append(f"{isi.alamat}: ditulis dalam bentuk ringkas (TULIS-17)")
            continue
        macam = _macam(isi)
        if macam is None:
            continue
        ada = {kata.partition(".")[0] for kata, _ in isi.kartu}
        wajib, aturan = _WAJIB[macam]
        for kata in wajib:
            if kata not in ada:
                kurang.append(f"{isi.alamat}: {macam} tanpa {kata} ({aturan})")
    return kurang


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    salah = 0
    for jalur in argv:
        for modul in baca(Path(jalur).read_text(encoding="utf-8"), markdown=True):
            kurang = periksa(modul)
            print(f"{'lengkap' if not kurang else 'belum lengkap':<14} {modul.nama_lengkap}")
            for k in kurang:
                print(f"  {k}")
            salah += bool(kurang)
    return 1 if salah else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
