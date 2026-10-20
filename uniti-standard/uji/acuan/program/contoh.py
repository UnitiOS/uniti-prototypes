"""Menjalankan contoh dan membandingkan hasilnya persis (08 §2.4).

Contoh dibaca menurut lampiran/A-tata-tulis.md §2.9. Setiap contoh dijalankan
di gudang fakta tersendiri (BUKTI-8), dengan susunan modulnya sendiri
(BUKTI-6). Nama setempat menjadi identitas hal di dalam contoh itu, sehingga
pemecah seri mengurutkannya menurut nama setempat (BUKTI-31).

Menjalankan, dari folder uji/acuan:

    python -m program.contoh kasus/00-contoh-bentuk.md
"""

from __future__ import annotations

import datetime as dt
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from . import operasi as op
from .baca import Aturan, Baris, Bagian, Contoh, Daftar, Konsep, Nama, PilihanIsi, Sifat, Titik, baca, urai_teks
from .hitung import BERNILAI, JENIS, Aksi, Fakta, Gudang, Ling, Penilai
from .nilai import (
    KOSONG, MACAM_ALASAN, UTC, Angka, BelumDiatur, Hal, KesalahanTulisan,
    Kumpulan, Pilihan, Rekaman, Teks, TidakDapatDihitung, angka, ke_saat, waktu, zona,
    satuan as baca_satuan,
)
from .susunan import Susunan
from .syarat import Penolakan, periksa

# 08 §2.3: bagian aksi yang tidak ditulis diisi aksi contoh baku.
PELAKU_CONTOH = Hal("‹pelaku contoh›", "pelaku contoh")

RAGAM = {"mengganti": "penggantian", "mengakhiri": "pengakhiran", "mengoreksi": "koreksi",
         "menarik": "penarikan", "menghitamkan": "penghitaman"}

_NAMA_SETEMPAT = re.compile(r"^[a-z][a-z0-9_]*$")
_BARIS_FAKTA = re.compile(r"^(?:([a-z][a-z0-9_]*):\s+)?([a-z][a-z0-9_]*)\s+(\S+)\s*(.*)$")
_EKOR_FAKTA = re.compile(
    r"^(.*?)(?:\s+dicatat\s+(.*?))?(?:\s+(" + "|".join(RAGAM) + r")\s+([a-z][a-z0-9_]*))?\s*$")
_TANYA = re.compile(r"^(.*?)\s+T:\s+(.*?)\s+D:\s+(.*)$")
_BAGIAN_TUNGGAL = ("macam", "nama", "penjelasan", "domain", "zona", "status", "alasan",
                   "pengganti", "fakta")


@dataclass(frozen=True)
class Laporan:
    contoh: str
    status: str        # lulus, gagal, belum diatur, kesalahan tulisan, batas penghitung, diganti
    keterangan: str = ""
    versi: str = ""
    diharapkan: str = ""  # bila gagal: hasil yang ditulis di contoh
    hasil: str = ""       # bila gagal: hasil yang didapat


def _rapikan(teks: str) -> str:
    return " ".join(teks.split())


class _Jalan:
    """Satu contoh yang sedang dijalankan. `fakta sama dengan` membaca contoh
    lain dengan nama setempat dan label yang sama."""

    def __init__(self, susunan: Susunan, contoh: Contoh, induk: _Jalan | None = None):
        self.susunan = susunan
        self.contoh = contoh
        self.modul = contoh.modul
        self.terpasang = susunan.terpasang(contoh.modul)
        self.hal: dict[str, Hal] = induk.hal if induk else {}
        self.label: dict[str, Fakta] = induk.label if induk else {}
        self.urutan: list[int] = induk.urutan if induk else [0]
        self.dibaca: list[str] = (induk.dibaca if induk else []) + [contoh.alamat]
        self.bagian: dict[str, Bagian] = {}
        self.berikut: list[Bagian] = []
        for b in contoh.bagian:
            if b.kata in ("tanya", "hasil", "aksi"):
                self.berikut.append(b)
            elif b.kata in _BAGIAN_TUNGGAL:
                if b.kata in self.bagian:
                    raise KesalahanTulisan(f"baris {b.nomor}: bagian {b.kata} ditulis dua kali")
                self.bagian[b.kata] = b
            else:
                raise KesalahanTulisan(f"baris {b.nomor}: bagian contoh tidak dikenal: {b.kata}")
        z = self.bagian.get("zona")
        self.zona = zona(z.teks()) if z else UTC  # BUKTI-29

    # Fakta

    def _saat(self, teks: str) -> dt.datetime:
        """Tanggal yang dipakai sebagai saat dibaca sebagai awal hari menurut
        zona contoh (lampiran A §2.9)."""
        return ke_saat(waktu(_rapikan(teks), self.zona), self.zona)

    def _nama_hal(self, nama: str) -> Hal:
        if not _NAMA_SETEMPAT.match(nama):
            raise KesalahanTulisan(f"nama setempat tidak sah: {nama!r}")
        return self.hal.setdefault(nama, Hal(nama, nama))

    def fakta(self) -> list[Fakta]:
        b = self.bagian.get("fakta")
        if b is None:
            raise KesalahanTulisan(f"{self.contoh.alamat}: contoh tanpa fakta (BUKTI-2)")
        hasil: list[Fakta] = []
        dicatat = None
        if b.isi.startswith("sama dengan "):
            lain = self.susunan.cari(self.modul, b.isi[len("sama dengan "):].strip(), (Contoh,))
            if lain.alamat in self.dibaca:
                raise KesalahanTulisan(f"fakta sama dengan berputar di {lain.alamat}")
            hasil += _Jalan(self.susunan, lain, self).fakta()
        elif b.isi.startswith("dicatat "):
            dicatat = self._saat(b.isi[len("dicatat "):])
        elif b.isi:
            raise KesalahanTulisan(f"baris {b.nomor}: tulis fakta dicatat … atau fakta sama dengan …")
        for baris in b.lanjutan:
            hasil.append(self._baris_fakta(baris, dicatat, None))
        return hasil

    def _baris_fakta(self, baris: Baris, dicatat: dt.datetime | None, aksi: Aksi | None) -> Fakta:
        """Satu fakta per baris (lampiran A §2.9, TULIS-18)."""
        salah = f"baris {baris.nomor}"
        m = _BARIS_FAKTA.match(baris.isi)
        if not m:
            raise KesalahanTulisan(f"{salah}: baris fakta tidak terbaca")
        label, nama_hal, nama_sifat, sisa = m.groups()
        nilai_teks = ""
        if sisa.startswith('"'):
            mq = re.match(r'"(?:[^"]|"")*"(?:@\S+)?', sisa)
            if not mq:
                raise KesalahanTulisan(f"{salah}: tanda petik tidak ditutup")
            nilai_teks, sisa = mq.group(), sisa[mq.end():]
        mb = re.search(r"(?:^|\s)berlaku\s+", sisa)
        if not mb:
            raise KesalahanTulisan(f"{salah}: fakta wajib menyebut waktu berlaku (TULIS-18)")
        if nilai_teks and sisa[:mb.start()].strip():
            raise KesalahanTulisan(f"{salah}: ada tulisan sesudah teks")
        nilai_teks = (nilai_teks or sisa[:mb.start()]).strip()
        berlaku_teks, dicatat_teks, kata_ragam, sasaran = _EKOR_FAKTA.match(sisa[mb.end():]).groups()

        hal = self._nama_hal(nama_hal)
        berlaku = waktu(_rapikan(berlaku_teks), self.zona)
        if aksi is not None:
            if dicatat_teks:
                raise KesalahanTulisan(f"{salah}: fakta aksi memakai waktu dicatat aksinya")
            dicatat = aksi.dicatat
        elif dicatat_teks:
            dicatat = self._saat(dicatat_teks)
        elif dicatat is None:
            raise KesalahanTulisan(f"{salah}: fakta wajib menyebut waktu dicatat (TULIS-18)")
        aksi = aksi or Aksi(dicatat, PELAKU_CONTOH)

        ragam = RAGAM[kata_ragam] if kata_ragam else "pernyataan"
        target = None
        if sasaran:
            if sasaran not in self.label:  # TULIS-19
                raise KesalahanTulisan(f"{salah}: sasaran {sasaran} tidak dikenal; beri label")
            target = self.label[sasaran]
        if (ragam in BERNILAI) != bool(nilai_teks):  # FAKTA-2
            raise KesalahanTulisan(f"{salah}: {ragam} {'wajib' if ragam in BERNILAI else 'tanpa'} nilai")

        if nama_sifat == "jenis":
            alamat = JENIS
            nilai = self.susunan.cari(self.modul, nilai_teks, (Konsep,)).alamat if nilai_teks else None
        else:
            sifat = self.susunan.cari(self.modul, nama_sifat, (Sifat,))  # HITUNG-5
            alamat = sifat.alamat
            nilai = self._nilai(nilai_teks, sifat, salah) if nilai_teks else None
        if target is not None and (target.hal != hal or target.sifat != alamat):  # FAKTA-9
            raise KesalahanTulisan(f"{salah}: sasaran {sasaran} tentang hal atau sifat lain")
        if (ragam in ("penggantian", "pengakhiran")  # FAKTA-10
                and ke_saat(berlaku, self.zona) <= ke_saat(target.berlaku, self.zona)):
            raise KesalahanTulisan(f"{salah}: {ragam} wajib berlaku sesudah sasarannya; "
                                   f"bila waktu berlaku sasarannya yang salah, pakai koreksi")

        self.urutan[0] += 1
        f = Fakta(hal, alamat, nilai, berlaku, dicatat, aksi, ragam, target, label, self.urutan[0])
        if label:
            if label in self.label:
                raise KesalahanTulisan(f"{salah}: label {label} dipakai dua kali")
            self.label[label] = f
        return f

    def _nilai(self, teks: str, sifat: Sifat, salah: str) -> object:
        """Nilai dibaca menurut jenis nilai sifatnya (lampiran A §2.9)."""
        j = sifat.jenis
        if j.jenis == "angka":
            return angka(teks)
        if j.jenis == "teks":
            m = re.fullmatch(r'"((?:[^"]|"")*)"(?:@([A-Za-z]+(?:-[A-Za-z0-9]+)*))?', teks)
            if not m:
                raise KesalahanTulisan(f"{salah}: teks ditulis di antara tanda petik")
            return Teks(m.group(1).replace('""', '"'), m.group(2))
        if j.jenis == "ya_tidak":
            if teks not in ("ya", "tidak"):
                raise KesalahanTulisan(f"{salah}: tulis ya atau tidak")
            return teks == "ya"
        if j.jenis in ("tanggal", "saat"):
            t = waktu(_rapikan(teks), self.zona)
            if isinstance(t, dt.datetime) != (j.jenis == "saat"):
                raise KesalahanTulisan(f"{salah}: {sifat.nama} bernilai {j.jenis}")
            return t
        if j.jenis == "pilihan":
            if self.susunan.cari_boleh_tidak_ada(self.modul, teks) is None:
                try:  # satuan ditulis seperti di notasi acuan: hari untuk d
                    teks = op.satuan_sebagai_pilihan(baca_satuan(teks)).alamat
                except KesalahanTulisan:
                    pass
            p = self.susunan.cari(self.modul, teks, (PilihanIsi,))
            if self.susunan.daftar(p) is not self.susunan.cari(sifat.modul, j.ke, (Daftar,)):
                raise KesalahanTulisan(f"{salah}: {teks} bukan pilihan dari {j.ke} (NILAI-14)")
            return Pilihan(p.alamat)
        return self._nama_hal(teks)  # rujukan

    # Menjalankan

    def jalankan(self) -> Laporan:
        alamat = self.contoh.alamat
        for kata in ("macam", "nama", "penjelasan"):  # BUKTI-2
            if kata not in self.bagian:
                raise KesalahanTulisan(f"{alamat}: contoh tanpa {kata} (BUKTI-2)")
        status = self.bagian["status"].teks() if "status" in self.bagian else "berlaku"
        if status == "diganti":
            if "alasan" not in self.bagian:
                raise KesalahanTulisan(f"{alamat}: contoh diganti wajib menyebut alasan (BUKTI-20)")
            return Laporan(alamat, "diganti", self.bagian["alasan"].teks(), self.modul.versi)
        if status != "berlaku":
            raise KesalahanTulisan(f"{alamat}: status berlaku atau diganti")
        macam = self.bagian["macam"].teks()
        if macam not in ("hitung", "terima", "tolak"):  # BUKTI-1
            raise KesalahanTulisan(f"{alamat}: macam hitung, terima, atau tolak")

        gudang = Gudang(self.fakta(), self.zona)
        kata = [b.kata for b in self.berikut]
        if macam == "hitung" and kata != ["tanya", "hasil"]:
            raise KesalahanTulisan(f"{alamat}: contoh hitung berisi satu tanya dan satu hasil")
        if macam == "tolak" and kata != ["aksi", "hasil"]:
            raise KesalahanTulisan(f"{alamat}: contoh tolak berisi satu aksi dan satu hasil")
        if macam == "terima" and (kata[:2] != ["aksi", "hasil"]
                                  or kata[2:] != ["tanya", "hasil"] * ((len(kata) - 2) // 2)):
            raise KesalahanTulisan(f"{alamat}: contoh terima berisi aksi dan hasil, "
                                   f"lalu pasangan tanya dan hasil")

        k = 0
        if macam != "hitung":
            aksi, fakta_aksi = self._aksi(self.berikut[0])
            penolakan = periksa(self.susunan, self.terpasang, gudang, fakta_aksi, aksi)
            beda = self._bandingkan_aksi(self.berikut[1], penolakan)
            if beda:
                return self._gagal(beda)
            gudang = gudang.tambah(fakta_aksi)
            k = 2
        while k < len(self.berikut):
            hasil = self._tanya(self.berikut[k], gudang)
            beda = self._bandingkan_hasil(self.berikut[k + 1], hasil)
            if beda:
                return self._gagal(beda)
            k += 2
        return Laporan(alamat, "lulus", versi=self.modul.versi)

    def _gagal(self, beda: tuple[str, str]) -> Laporan:
        diharapkan, hasil = beda
        return Laporan(self.contoh.alamat, "gagal", f"diharapkan {diharapkan}, hasilnya {hasil}",
                       self.modul.versi, diharapkan, hasil)

    def _aksi(self, b: Bagian) -> tuple[Aksi, list[Fakta]]:
        """`aksi dicatat …, pelaku x, penyetuju y` (lampiran A §2.9)."""
        dicatat, pelaku, penyetuju = None, PELAKU_CONTOH, KOSONG
        for bagian in b.isi.split(","):
            kata, _, isi = bagian.strip().partition(" ")
            if kata == "dicatat":
                dicatat = self._saat(isi)
            elif kata == "pelaku":
                pelaku = self._nama_hal(isi.strip())
            elif kata == "penyetuju":
                penyetuju = self._nama_hal(isi.strip())
            else:
                raise KesalahanTulisan(f"baris {b.nomor}: bagian aksi tidak dikenal: {kata}")
        if dicatat is None:
            raise KesalahanTulisan(f"baris {b.nomor}: aksi wajib menyebut waktu dicatat")
        aksi = Aksi(dicatat, pelaku, penyetuju)
        return aksi, [self._baris_fakta(x, None, aksi) for x in b.lanjutan]

    def _tanya(self, b: Bagian, gudang: Gudang) -> object:
        """Hasil pertanyaan, atau TidakDapatDihitung sebagai hasil."""
        m = _TANYA.match(b.teks())
        if not m:
            raise KesalahanTulisan(f"baris {b.nomor}: tulis tanya hal.sifat  T: …  D: …")
        n = urai_teks(m.group(1), self.zona, b.nomor)
        if not (isinstance(n, Titik) and isinstance(n.dasar, Nama) and n.dasar.nama in self.hal):
            raise KesalahanTulisan(f"baris {b.nomor}: pertanyaan ditulis hal.sifat dengan nama setempat")
        T = waktu(_rapikan(m.group(2)), self.zona)
        penilai = Penilai(self.susunan, self.terpasang, gudang, self._saat(m.group(3)))
        ling = Ling(T, self.modul, nama=dict(self.hal))
        try:
            args = None if n.argumen is None else [penilai.nilai(a, ling) for a in n.argumen]
            return penilai.baca(self.hal[n.dasar.nama], n.nama, args, T, self.modul, tanya=True)
        except TidakDapatDihitung as e:
            return e

    # Membandingkan (08 §2.4, BUKTI-5)

    def _harapan(self, teks: str) -> object:
        n = urai_teks(teks, self.zona)
        penilai = Penilai(self.susunan, self.terpasang, Gudang([], self.zona),
                          dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc))
        return penilai.nilai(n, Ling(None, self.modul, nama=dict(self.hal)))

    def _bandingkan_hasil(self, b: Bagian, hasil: object) -> tuple[str, str] | None:
        if b.kata != "hasil":
            raise KesalahanTulisan(f"baris {b.nomor}: seharusnya hasil")
        teks = b.teks()
        ditulis = _tulis(hasil)
        if teks.startswith("tidak dapat dihitung:"):
            macam = teks.split(":", 1)[1].strip()
            if macam not in MACAM_ALASAN:  # TULIS-20
                raise KesalahanTulisan(f"baris {b.nomor}: macam alasan tidak dikenal: {macam}")
            if isinstance(hasil, TidakDapatDihitung) and hasil.macam == macam:
                return None
        elif isinstance(hasil, TidakDapatDihitung):
            pass
        elif teks == "kosong":
            if hasil is KOSONG:
                return None
        elif _sama(self._harapan(teks), hasil):
            return None
        return teks, ditulis

    def _bandingkan_aksi(self, b: Bagian, penolakan: list[Penolakan]) -> tuple[str, str] | None:
        """Contoh tolak lulus bila semua penolakan oleh syarat yang disebut, dan
        hal serta waktu yang disebut ada di antaranya (BUKTI-32)."""
        if b.kata != "hasil":
            raise KesalahanTulisan(f"baris {b.nomor}: seharusnya hasil")
        teks = b.teks()
        ditulis = "; ".join(map(str, penolakan)) or "diterima"
        if teks == "diterima":
            return None if not penolakan else (teks, ditulis)
        bagian = [x.strip() for x in teks.split(",")]
        if not bagian[0].startswith("ditolak oleh "):
            raise KesalahanTulisan(f"baris {b.nomor}: tulis diterima, atau ditolak oleh …")
        oleh = bagian[0][len("ditolak oleh "):].strip()
        if not re.fullmatch(r"[A-Z]+-\d+", oleh):
            syarat = self.susunan.cari(self.modul, oleh, (Aturan,))
            if syarat.macam != "syarat":
                raise KesalahanTulisan(f"baris {b.nomor}: {oleh} bukan syarat")
            oleh = syarat.alamat
        hal = pada = None
        for x in bagian[1:]:
            kata, _, isi = x.partition(" ")
            if kata == "hal":
                hal = self._nama_hal(isi.strip())
            elif kata == "pada":
                pada = waktu(_rapikan(isi), self.zona)
            else:
                raise KesalahanTulisan(f"baris {b.nomor}: tulis hal … atau pada …")
        cocok = (penolakan and all(p.oleh == oleh for p in penolakan)
                 and any((hal is None or p.hal == hal)
                         and (pada is None or op.sama(p.pada, pada, self.zona))
                         for p in penolakan))
        return None if cocok else (teks, ditulis)


def _sama(a: object, b: object) -> bool:
    """Sama persis: angka dengan satuannya; kumpulan tanpa melihat urutan."""
    if type(a) is not type(b):
        return False
    if isinstance(a, Kumpulan):
        sisa = list(b.anggota)
        for x in a.anggota:
            k = next((i for i, y in enumerate(sisa) if _sama(x, y)), None)
            if k is None:
                return False
            sisa.pop(k)
        return not sisa
    if isinstance(a, Rekaman):
        return (a.nama_bagian() == b.nama_bagian()
                and all(_sama(a.baca(n), b.baca(n)) for n in a.nama_bagian()))
    return a == b


def _tulis(x: object) -> str:
    if isinstance(x, TidakDapatDihitung):
        return f"tidak dapat dihitung: {x.macam} ({x.keterangan})"
    if isinstance(x, bool):
        return "ya" if x else "tidak"
    if isinstance(x, Kumpulan):
        return "[" + ", ".join(map(_tulis, x.anggota)) + "]"
    if isinstance(x, (Angka, Hal)) or x is KOSONG:
        return str(x) if isinstance(x, Angka) else repr(x)
    return repr(x)


def jalankan_contoh(susunan: Susunan, contoh: Contoh) -> Laporan:
    versi = contoh.modul.versi
    try:
        return _Jalan(susunan, contoh).jalankan()
    except BelumDiatur as e:
        return Laporan(contoh.alamat, "belum diatur", str(e), versi)
    except KesalahanTulisan as e:
        return Laporan(contoh.alamat, "kesalahan tulisan", str(e), versi)
    except NotImplementedError as e:
        return Laporan(contoh.alamat, "batas penghitung", str(e), versi)


def baca_berkas(*jalur: str | Path) -> Susunan:
    modul = []
    for j in jalur:
        teks = Path(j).read_text(encoding="utf-8")
        modul += baca(teks, markdown=str(j).endswith(".md"))
    return Susunan(modul)


def jalankan(susunan: Susunan) -> list[Laporan]:
    return [jalankan_contoh(susunan, isi)
            for m in susunan.semua_modul() for isi in m.isi.values()
            if isinstance(isi, Contoh)]


def main(argv: list[str] | None = None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    jalur = sys.argv[1:] if argv is None else argv
    if not jalur:
        print("pakai: python -I -m program.contoh berkas.md …")
        return 2
    susunan = baca_berkas(*jalur)
    laporan = jalankan(susunan)
    alamat = [m.alamat for m in susunan.semua_modul()]
    for lap in laporan:
        # Alamat contoh tidak memuat versi (02 §2.3); versinya ditampilkan
        # bila modulnya terbaca dalam lebih dari satu versi.
        versi = f" ({lap.versi})" if alamat.count(lap.contoh.rpartition("/")[0]) > 1 else ""
        print(f"{lap.status:<18} {lap.contoh}{versi}")
        if lap.status != "lulus" and lap.keterangan:
            print(f"{'':<18}   {lap.keterangan}")
    lulus = sum(lap.status == "lulus" for lap in laporan)
    print(f"\n{lulus} dari {len(laporan)} contoh lulus")
    return 0 if all(lap.status in ("lulus", "diganti") for lap in laporan) else 1


if __name__ == "__main__":
    sys.exit(main())
