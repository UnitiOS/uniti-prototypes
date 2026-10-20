"""Pemeriksaan aksi: diterima atau ditolak.

Dua macam penolakan: oleh aturan bentuk (04 §2.7: KONSEP-6, KONSEP-18,
NILAI-16) dan oleh syarat (06 §2.12). Fakta awal sebuah contoh tidak
diperiksa (BUKTI-30); yang diperiksa hanya aksi.

Hal dan waktu tempat syarat dibaca: 06 §2.12 langkah 1 sampai 3, HITUNG-38
dan HITUNG-57 (keputusan 0047).
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass

from .baca import Aturan, Khusus, Konsep, Modul, Panggil, Sifat, Tetap
from .hitung import BERNILAI, JENIS, Aksi, Fakta, Gudang, Penilai
from .nilai import Hal, KesalahanTulisan, TidakDapatDihitung
from .susunan import Susunan


@dataclass(frozen=True)
class Penolakan:
    """Satu penolakan (06 §2.12, HITUNG-41)."""

    oleh: str                 # alamat syarat, atau nomor aturan bentuk
    hal: Hal
    pada: object              # waktu berlaku tempat aksi gagal
    modul: str | None = None  # modul asal syarat, dengan versi persis
    pesan: str | None = None
    alasan: str | None = None  # macam alasan, bila syarat tidak dapat dihitung

    def __str__(self) -> str:
        teks = f"ditolak oleh {self.oleh}, hal {self.hal!r}, pada {self.pada}"
        if self.alasan:
            teks += f" (tidak dapat dihitung: {self.alasan})"
        return teks


class Pemeriksa:
    def __init__(self, susunan: Susunan, terpasang: list[Modul], sebelum: Gudang,
                 fakta_aksi: list[Fakta], aksi: Aksi):
        self.susunan = susunan
        self.terpasang = terpasang
        self.aksi = aksi
        self.fakta_aksi = fakta_aksi
        self.sesudah = sebelum.tambah(fakta_aksi)
        self.penilai_sebelum = Penilai(susunan, terpasang, sebelum, aksi.dicatat)
        self.penilai = Penilai(susunan, terpasang, self.sesudah, aksi.dicatat,
                               aksi=aksi, sebelum=self.penilai_sebelum)
        # `sebelum(…)` di dalam syarat dibaca dengan penilai tanpa fakta aksi,
        # tetapi tetap boleh membaca `aksi_ini`.
        self.penilai_sebelum.aksi = aksi

    def periksa(self) -> list[Penolakan]:
        """Semua penolakan; aksi diterima bila daftarnya kosong."""
        return self._aturan_bentuk() + self._syarat()

    # Aturan bentuk (04 §2.7)

    def _jenis(self, hal: Hal, T: object) -> list[str]:
        return [f.nilai for f in self.penilai.jenis(hal, T)]

    def _leluhur(self, jenis: list[str]) -> list[str]:
        hasil: list[str] = []
        for j in jenis:
            hasil += [k for k in self.susunan.leluhur(j, self.terpasang) if k not in hasil]
        return hasil

    def _berlaku_untuk(self, konsep: list[str]) -> dict[str, bool]:
        """Sifat yang berlaku untuk konsep-konsep itu, dan apakah wajib."""
        hasil: dict[str, bool] = {}
        for m in self.terpasang:
            for b in m.berlaku:
                if self.susunan.cari(m, b.konsep, (Konsep,)).alamat in konsep:
                    for nama, wajib in b.sifat:
                        alamat = self.susunan.cari(m, nama, (Sifat,)).alamat
                        hasil[alamat] = hasil.get(alamat, False) or wajib
        return hasil

    def _aturan_bentuk(self) -> list[Penolakan]:
        # KONSEP-6 dan NILAI-16 hanya untuk fakta yang menyatakan nilai, dan
        # dibaca pada waktu berlaku fakta itu (keputusan 0054).
        tolak: list[Penolakan] = []
        for f in self.fakta_aksi:
            if f.sifat == JENIS or f.ragam not in BERNILAI:
                continue
            sifat = self._berlaku_untuk(self._leluhur(self._jenis(f.hal, f.berlaku)))
            if f.sifat not in sifat:  # KONSEP-6
                tolak.append(Penolakan("KONSEP-6", f.hal, f.berlaku))
            kartu = self._kartu(f.sifat)
            if kartu is not None and kartu.jenis.jenis == "rujukan" and f.nilai is not None:
                tujuan = self.susunan.cari(kartu.modul, kartu.jenis.ke, (Konsep,)).alamat
                if not self.penilai.adalah(f.nilai, tujuan, f.berlaku):  # NILAI-16
                    tolak.append(Penolakan("NILAI-16", f.hal, f.berlaku))
        for hal, T in dict.fromkeys(_disentuh(self.fakta_aksi)):
            wajib = self._berlaku_untuk(self._leluhur(self._jenis(hal, T)))
            for alamat, w in wajib.items():  # KONSEP-18
                kartu = self._kartu(alamat)
                satu = kartu is not None and not kartu.jenis.banyak
                if w and not self.sesudah.berlaku(hal, alamat, T, self.aksi.dicatat, satu):
                    tolak.append(Penolakan("KONSEP-18", hal, T))
                    break
        return tolak

    def _kartu(self, alamat: str) -> Sifat | None:
        alamat_modul, _, nama = alamat.rpartition("/")
        for m in self.terpasang:
            if m.alamat == alamat_modul and isinstance(m.isi.get(nama), Sifat):
                return m.isi[nama]
        return None

    # Syarat (06 §2.12)

    def _syarat(self) -> list[Penolakan]:
        # HITUNG-38 dan HITUNG-57 (A18, A31). Syarat yang membaca aksi
        # dibaca hanya untuk hal yang disentuh aksi, pada waktu berlaku aksi.
        # Syarat lain dibaca untuk setiap hal dari konsepnya, pada waktu
        # berlaku aksi dan pada setiap waktu berlaku fakta yang lebih kemudian;
        # hal yang hasilnya tidak berubah tidak pernah menolak (langkah 3).
        tolak: list[Penolakan] = []
        waktu_aksi = list(dict.fromkeys(T for _, T in _disentuh(self.fakta_aksi)))
        awal = min(waktu_aksi, key=self.sesudah.saat)
        disentuh = {f.hal for f in self.fakta_aksi}
        waktu_lain = waktu_aksi + [
            f.berlaku for f in self.sesudah.fakta
            if f.dicatat <= self.aksi.dicatat
            and self.sesudah.saat(f.berlaku) > self.sesudah.saat(awal)]
        waktu_lain = sorted(dict.fromkeys(waktu_lain), key=self.sesudah.saat)
        for m in self.terpasang:
            for s in m.isi.values():
                if not (isinstance(s, Aturan) and s.macam == "syarat"):
                    continue
                konsep = self.susunan.cari(s.modul, s.konsep, (Konsep,)).alamat
                if membaca_aksi(s.ungkapan):
                    for T in sorted(waktu_aksi, key=self.sesudah.saat):
                        tolak += self._syarat_pada(s, konsep, T, disentuh)
                else:
                    for T in waktu_lain:
                        tolak += self._syarat_pada(s, konsep, T)
        return tolak

    def _syarat_pada(self, s: Aturan, konsep: str, T: object,
                     hanya: set[Hal] | None = None) -> list[Penolakan]:
        tolak = []
        sebelum_ada = set(self.penilai_sebelum.hal_dari(konsep, T))
        for h in self.penilai.hal_dari(konsep, T):
            if hanya is not None and h not in hanya:
                continue
            sesudah, alasan = self._baca(self.penilai, s, h, T)
            if sesudah:
                continue
            # Ditolak bila sebelum aksi bernilai ya atau belum ada (langkah 3).
            # Syarat yang membaca aksi tidak punya nilai sebelum aksi, jadi
            # dianggap belum ada (HITUNG-57).
            if (h in sebelum_ada and hanya is None
                    and not self._baca(self.penilai_sebelum, s, h, T)[0]):
                continue
            tolak.append(Penolakan(s.alamat, h, T, s.modul.nama_lengkap,
                                   s.pesan.get("id"), alasan))
        return tolak

    @staticmethod
    def _baca(penilai: Penilai, s: Aturan, h: Hal, T: object) -> tuple[bool, str | None]:
        """Syarat yang tidak dapat dihitung tidak terpenuhi (HITUNG-39)."""
        try:
            return penilai.hitung(s, h, [], T), None
        except TidakDapatDihitung as e:
            return False, e.macam


def _disentuh(fakta: list[Fakta]) -> list[tuple]:
    """Hal dan waktu berlaku yang disentuh aksi: waktu berlaku setiap fakta,
    dan waktu berlaku sasaran koreksi, penarikan, dan penghitaman (04 §2.7,
    keputusan 0053). Penggantian dan pengakhiran hanya mengubah keadaan sejak
    waktu berlakunya sendiri."""
    hasil = []
    for f in fakta:
        hasil.append((f.hal, f.berlaku))
        if f.ragam in ("koreksi", "penarikan", "penghitaman"):
            hasil.append((f.hal, f.sasaran.berlaku))
    return hasil


def membaca_aksi(n: object) -> bool:
    """Apakah ungkapan syarat memakai `sebelum(…)` atau `aksi_ini`."""
    if isinstance(n, Panggil) and n.nama == "sebelum":
        return True
    if isinstance(n, Khusus) and n.kata == "aksi_ini":
        return True
    if isinstance(n, (list, tuple)):
        return any(membaca_aksi(x) for x in n)
    if is_dataclass(n) and not isinstance(n, (Tetap, type)):
        return any(membaca_aksi(getattr(n, f.name)) for f in fields(n))
    return False


def periksa(susunan: Susunan, terpasang: list[Modul], sebelum: Gudang,
            fakta_aksi: list[Fakta], aksi: Aksi) -> list[Penolakan]:
    if not fakta_aksi:
        raise KesalahanTulisan("aksi tanpa fakta")
    return Pemeriksa(susunan, terpasang, sebelum, fakta_aksi, aksi).periksa()
