"""Percobaan inti hitung dan pustaka hitung.

Menjalankan contoh pustaka hitung dan contoh dokumen bentuk, lalu
membandingkan bantu di pustaka dengan operasi lama yang digantikannya.

Saat percobaan dijalankan pertama kali, penghitung acuan masih memakai
daftar operasi lama, sehingga inti dipasang dengan menambal program di
proses ini saja. Sesudah keputusan 0045 program sendiri memakai inti, dan
operasi lama disimpan di `lama.py` hanya sebagai pembanding. Jalankan dari
folder `uji/acuan`:

    python -m percobaan.inti
"""

from __future__ import annotations

import datetime as dt
import random
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

from program import operasi as op
from program.contoh import baca_berkas, jalankan
from program.hitung import JENIS, Aksi, Fakta, Gudang, Penilai
from program.nilai import (
    KOSONG, UTC, Angka, BelumDiatur, Hal, KesalahanTulisan, Kumpulan,
    Pilihan, Rekaman, TidakDapatDihitung, satuan,
)

from . import lama

FOLDER = Path(__file__).parent
PUSTAKA = FOLDER.parent / "pustaka" / "hitung.md"


# --- Pembanding -------------------------------------------------------------

def hasil(f):
    """Nilai, atau ('tdd', macam), ('tulisan',), ('belum diatur',)."""
    try:
        return ("nilai", f())
    except TidakDapatDihitung as e:
        return ("tdd", e.macam)
    except KesalahanTulisan as e:
        return ("tulisan", str(e)[:60])
    except BelumDiatur as e:
        return ("belum diatur", str(e)[:60])


def sama_hasil(a, b) -> bool:
    if a[0] != b[0]:
        return False
    if a[0] == "nilai":
        x, y = a[1], b[1]
        if isinstance(x, Kumpulan) and isinstance(y, Kumpulan):
            return len(x) == len(y) and all(
                r1.baca("anggota") == r2.baca("anggota")
                and op.sama(r1.baca("bagian"), r2.baca("bagian"), UTC)
                for r1, r2 in zip(x.anggota, y.anggota))
        try:
            return op.sama(x, y, UTC) and getattr(x, "satuan", None) == getattr(y, "satuan", None)
        except KesalahanTulisan:
            return False
    if a[0] == "tdd":
        return a[1] == b[1]
    return True


class Pembanding:
    def __init__(self, susunan, hal: list[Hal]):
        self.susunan = susunan
        self.pustaka = next(m for m in susunan.semua_modul() if m.alamat == "uniti/hitung")
        D = dt.datetime(2026, 12, 1, tzinfo=UTC)
        aksi = Aksi(D, Hal("pelaku"))
        fakta = []
        for i, h in enumerate(hal):
            # Pemecah seri sengaja berbeda dari urutan nama.
            berlaku = dt.date(2026, 1, 1 + (i * 7) % 28)
            fakta.append(Fakta(h, JENIS, "x", berlaku, D, aksi, urutan=i))
        self.penilai = Penilai(susunan, [self.pustaka], Gudang(fakta), D)
        self.T = dt.date(2026, 6, 1)
        self.catatan = Counter()
        self.beda: list[str] = []

    def pilihan(self, nama):
        return Pilihan(f"uniti/hitung/{nama}")

    def pustaka_(self, nama, *args):
        aturan = self.pustaka.isi[nama]
        return hasil(lambda: self.penilai.hitung(aturan, None, list(args), self.T))

    def pustaka_bagi_habis(self, total, daftar, ke, sisa):
        """Kumpulan yang tidak berurutan diurutkan dulu oleh pemakainya,
        dengan `menurut_anggota`."""
        if not daftar.berurutan:
            urut = self.pustaka_("menurut_anggota", daftar)
            if urut[0] != "nilai":
                return urut
            daftar = urut[1]
        return self.pustaka_("bagi_habis", total, daftar, ke, sisa)

    def catat(self, op_nama, masukan, bawaan, pustaka):
        if sama_hasil(bawaan, pustaka):
            golongan = "sama"
        elif bawaan[0] == "tdd" and pustaka == ("tdd", "dinyatakan aturan"):
            golongan = f"alasan berganti: {bawaan[1]} → dinyatakan aturan"
        elif bawaan[0] == "tulisan" and pustaka == ("tdd", "dinyatakan aturan"):
            golongan = "kesalahan tulisan → dinyatakan aturan"
        else:
            golongan = "BEDA"
            if len(self.beda) < 6 or (len(self.beda) < 12 and masukan[-1] != "berurutan"):
                self.beda.append(f"{op_nama}{masukan}: bawaan {bawaan}, pustaka {pustaka}")
        if masukan[-1] in ("berurutan", "tidak berurutan"):
            golongan += f" ({masukan[-1]})"
        self.catatan[(op_nama, golongan)] += 1


def bandingkan_semua(b: Pembanding, hal: list[Hal], putaran: int = 400) -> None:
    r = random.Random(20261019)
    murni = Angka(0).satuan
    idr = satuan("IDR")

    def angka_acak(s=murni, ulang=None):
        if ulang and r.random() < 0.3:
            return r.choice(ulang)
        return Angka(Fraction(r.randint(-400, 400), r.choice([1, 2, 4, 5, 10, 3, 7])), s)

    for _ in range(putaran):
        # rata, median, persentil
        n = r.choice([0, 1, 2, 3, 4, 5, 8])
        s = r.choice([murni, idr])
        nilai: list[Angka] = []
        for _ in range(n):
            nilai.append(angka_acak(s, nilai))
        for berurutan in (True, False):
            k = Kumpulan(tuple(nilai), berurutan)
            masukan = (tuple(map(str, nilai)), "berurutan" if berurutan else "tidak berurutan")
            b.catat("rata", masukan, hasil(lambda: lama.rata(nilai)), b.pustaka_("rata", k))
            b.catat("median", masukan, hasil(lambda: lama.median(nilai, UTC)),
                    b.pustaka_("median", k))
            p = r.choice([Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(9, 10),
                          Fraction(1), Fraction(0), Fraction(11, 10), Fraction(-1, 2),
                          Fraction(1, 3)])
            b.catat("persentil", masukan + (str(p),),
                    hasil(lambda: lama.persentil(nilai, Angka(p), UTC)),
                    b.pustaka_("persentil", k, Angka(p)))

        # bulatkan
        ke = r.choice([Angka(1), Angka(Fraction(1, 2)), Angka(Fraction(5, 100)), Angka(1000),
                       Angka(1, idr), Angka(500, idr)])
        x = angka_acak(r.choice([murni, idr]))
        if r.random() < 0.2:
            x = Angka(x.nilai.numerator * ke.nilai / 2 * r.choice([1, -1, 3, -3]), x.satuan)
        for cara in ("biasa", "ke_atas", "ke_bawah"):
            b.catat("bulatkan", (str(x), str(ke), cara), hasil(lambda: lama.bulatkan(x, ke, cara)),
                    b.pustaka_("bulatkan", x, ke, b.pilihan(cara)))

        # ubah uang
        harga = Angka(Fraction(r.randint(1, 900), r.choice([1, 2, 100])),
                      r.choice([idr, satuan("USD")]))
        kurs_ada = r.random() < 0.6
        kurs = Angka(16000, satuan("IDR/USD"))

        def kurs_bawaan():
            if not kurs_ada:
                raise TidakDapatDihitung("nilai kosong", "kurs belum dicatat")
            return kurs
        b.catat("ubah", (str(harga), "IDR", "kurs" if kurs_ada else "tanpa kurs"),
                hasil(lambda: lama.ubah(harga, idr, kurs_bawaan)),
                b.pustaka_("ubah_uang", harga, Pilihan(op.DAFTAR_SATUAN + "/IDR"),
                           kurs if kurs_ada else KOSONG))

        # bagi_habis
        m = r.choice([0, 1, 2, 3, 4, 6])
        anggota = r.sample(hal, m)
        bobot = [Angka(r.choice([0, 1, 1, 2, 3, 5, 120, 80, 100, -1 if r.random() < 0.05 else 7]),
                       satuan("m²")) for _ in anggota]
        total = Angka(r.choice([10_000_000, 100, 7, -100, 1, 0, 10]) +
                      (Fraction(1, 2) if r.random() < 0.1 else 0), idr)
        kek = r.choice([Angka(1, idr), Angka(5, idr)])
        for cara in ("terbesar", "ke_awal", "ke_akhir"):
            for berurutan in (False, True):
                if berurutan:
                    urut = list(zip(anggota, bobot))
                else:
                    urut = sorted(zip(anggota, bobot), key=lambda p: b.penilai.seri(p[0], b.T))

                def bawaan():
                    bagian = lama.bagi_habis(total, [w for _, w in urut], kek, cara)
                    return Kumpulan(tuple(Rekaman({"anggota": h, "bagian": x})
                                          for (h, _), x in zip(urut, bagian)), True)
                daftar = Kumpulan(tuple(Rekaman({"anggota": h, "bobot": w})
                                        for h, w in zip(anggota, bobot)), berurutan)
                sisa = {"terbesar": "pecahan_terbesar"}.get(cara, cara)
                b.catat("bagi_habis",
                        (str(total), tuple(f"{h!r}:{w}" for h, w in zip(anggota, bobot)),
                         str(kek), cara, "berurutan" if berurutan else "tidak berurutan"),
                        hasil(bawaan), b.pustaka_bagi_habis(total, daftar, kek, b.pilihan(sisa)))


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    berkas = [PUSTAKA, FOLDER.parent / "kasus" / "00-contoh-bentuk.md"]
    print("== Contoh, dengan inti ==")
    laporan = jalankan(baca_berkas(*berkas))
    for lap in laporan:
        print(f"{lap.status:<18} {lap.contoh}")
        if lap.status != "lulus" and lap.keterangan:
            print(f"{'':<18}   {lap.keterangan}")
    print(f"{sum(l.status == 'lulus' for l in laporan)} dari {len(laporan)} contoh lulus\n")

    print("== Pustaka dibandingkan dengan operasi bawaan ==")
    hal = [Hal(f"h{i}", f"h{i}") for i in range(8)]
    b = Pembanding(baca_berkas(PUSTAKA), hal)
    bandingkan_semua(b, hal)
    for (nama, golongan), n in sorted(b.catatan.items()):
        print(f"{nama:<11} {golongan:<55} {n}")
    if b.beda:
        print("\nContoh perbedaan:")
        for x in b.beda:
            print(" ", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
