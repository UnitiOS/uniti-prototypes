"""Susunan modul dan pencarian nama.

Mengikuti bentuk/02-alamat.md dan lampiran/A-tata-tulis.md §2.5: nama
singkat dicari di modul tempat tulisan itu berada dan di modul-modul yang
dipakainya; alamat lengkap hanya boleh menunjuk modul itu sendiri atau modul
yang dipakainya dengan versi persis (HITUNG-17).
"""

from __future__ import annotations

from .baca import Daftar, Isi, Konsep, Modul, PilihanIsi
from .nilai import KesalahanTulisan, Pilihan


class Susunan:
    """Semua modul yang terbaca, dari satu tulisan atau lebih."""

    def __init__(self, modul: list[Modul]):
        self._modul: dict[tuple[str, str], Modul] = {}
        for m in modul:
            if (m.alamat, m.versi) in self._modul:
                raise KesalahanTulisan(f"modul {m.nama_lengkap} ditulis dua kali")
            self._modul[(m.alamat, m.versi)] = m
        self._periksa_jembatan()
        self._periksa_tambahan_pilihan()
        self._periksa_wajib()

    def _periksa_wajib(self) -> None:
        """Sifat hanya boleh dinyatakan wajib oleh pemilik konsepnya
        (KONSEP-8). Konsep di modul yang tidak terbaca dilewati."""
        for m in self._modul.values():
            pemilik = m.alamat.partition("/")[0]
            for b in m.berlaku:
                if not any(wajib for _, wajib in b.sifat):
                    continue
                try:
                    konsep = self.cari(m, b.konsep, (Konsep,))
                except KesalahanTulisan:
                    continue
                if konsep.modul.alamat.partition("/")[0] != pemilik:
                    raise KesalahanTulisan(
                        f"{m.nama_lengkap}: sifat wajib untuk {konsep.alamat}, "
                        f"padahal konsep itu milik pihak lain (KONSEP-8)")

    def _periksa_tambahan_pilihan(self) -> None:
        """Pilihan dari modul lain hanya boleh masuk ke daftar terbuka
        (NILAI-13). Daftar kode selalu tertutup (03 §2.6)."""
        for m in self._modul.values():
            for isi in m.isi.values():
                if isinstance(isi, PilihanIsi) and "/" in isi.daftar:
                    daftar = self.daftar(isi)
                    if daftar.modul.alamat != m.alamat and not daftar.terbuka:
                        raise KesalahanTulisan(
                            f"{isi.alamat}: {daftar.alamat} tertutup (NILAI-13)")

    def _periksa_jembatan(self) -> None:
        """Jembatan ke isi Uniti yang modulnya terbaca: isinya wajib ada, dan
        sama macamnya (HUBUNGAN-12). Jembatan ke modul yang tidak terbaca, dan
        ke standar luar, tidak bisa diperiksa di sini."""
        for m in self._modul.values():
            for isi in m.isi.values():
                for hubungan, tujuan in isi.jembatan:
                    if "://" in tujuan:
                        continue
                    alamat, _, nama = tujuan.rpartition("/")
                    versi = [x for x in self._modul.values() if x.alamat == alamat]
                    if not versi:
                        continue
                    lain = [x.isi[nama] for x in versi if nama in x.isi]
                    if not lain:
                        raise KesalahanTulisan(f"{isi.alamat}: {hubungan} {tujuan} tidak ada")
                    if any(type(x) is not type(isi) for x in lain):
                        raise KesalahanTulisan(
                            f"{isi.alamat}: {hubungan} {tujuan} bukan isi yang sama macamnya (HUBUNGAN-12)")

    def semua_modul(self) -> list[Modul]:
        return list(self._modul.values())

    def dipakai(self, m: Modul) -> list[Modul]:
        hasil = []
        for alamat, versi in m.pakai:
            if (alamat, versi) not in self._modul:
                raise KesalahanTulisan(
                    f"{m.nama_lengkap} memakai {alamat}@{versi}, yang tidak terbaca")
            hasil.append(self._modul[(alamat, versi)])
        return hasil

    def terpasang(self, m: Modul) -> list[Modul]:
        """Modul `m` beserta semua modul yang dipakainya, langsung atau
        tidak (08 §2.2: susunan modul sebuah contoh)."""
        hasil: list[Modul] = []

        def kunjungi(x: Modul) -> None:
            if x in hasil:
                return
            for lain in hasil:
                if lain.alamat == x.alamat:
                    raise KesalahanTulisan(
                        f"dua versi {x.alamat} dalam satu susunan: {lain.versi} dan {x.versi}")
            hasil.append(x)
            for y in self.dipakai(x):
                kunjungi(y)

        kunjungi(m)
        return hasil

    # Pencarian nama

    def cari(self, m: Modul, tulisan: str, macam: tuple[type, ...] = (Isi,)) -> Isi:
        isi = self.cari_boleh_tidak_ada(m, tulisan)
        if isi is None:
            raise KesalahanTulisan(f"nama tidak dikenal dari {m.alamat}: {tulisan}")
        if not isinstance(isi, macam):
            jenis = " atau ".join(k.__name__.lower() for k in macam)
            raise KesalahanTulisan(f"{tulisan} bukan {jenis}")
        return isi

    def cari_boleh_tidak_ada(self, m: Modul, tulisan: str) -> Isi | None:
        if "/" in tulisan:
            alamat, _, nama = tulisan.rpartition("/")
            for x in [m] + self.dipakai(m):
                if x.alamat == alamat:
                    return x.isi.get(nama)
            raise KesalahanTulisan(
                f"{tulisan}: modul {alamat} tidak dipakai oleh {m.alamat} (HITUNG-17)")
        temu = [x.isi[tulisan] for x in [m] + self.dipakai(m) if tulisan in x.isi]
        if len(temu) > 1:
            raise KesalahanTulisan(
                f"{tulisan} ada di lebih dari satu modul; tulis alamat lengkapnya (TULIS-9)")
        return temu[0] if temu else None

    def pilihan(self, m: Modul, nama: str) -> Pilihan | None:
        """Pilihan yang terlihat dari modul `m`, atau None."""
        isi = self.cari_boleh_tidak_ada(m, nama)
        return Pilihan(isi.alamat) if isinstance(isi, PilihanIsi) else None

    def daftar(self, p: PilihanIsi) -> Daftar:
        return self.cari(p.modul, p.daftar, (Daftar,))

    # Konsep turunan (04 §2.4)

    def konsep_beralamat(self, alamat: str, terpasang: list[Modul]) -> Konsep | None:
        alamat_modul, _, nama = alamat.rpartition("/")
        for m in terpasang:
            if m.alamat == alamat_modul:
                isi = m.isi.get(nama)
                return isi if isinstance(isi, Konsep) else None
        return None

    def adalah(self, jenis: str, konsep: str, terpasang: list[Modul]) -> bool:
        """Apakah konsep beralamat `jenis` sama dengan `konsep`, atau
        turunannya (KONSEP-12)."""
        dilihat = []
        while jenis is not None:
            if jenis == konsep:
                return True
            if jenis in dilihat:
                raise KesalahanTulisan(f"rantai induk berputar: {' → '.join(dilihat)} (KONSEP-10)")
            dilihat.append(jenis)
            k = self.konsep_beralamat(jenis, terpasang)
            if k is None or k.induk is None:
                return False
            jenis = self.cari(k.modul, k.induk, (Konsep,)).alamat
        return False

    def leluhur(self, jenis: str, terpasang: list[Modul]) -> list[str]:
        """Konsep beralamat `jenis` beserta semua induknya."""
        hasil = [jenis]
        k = self.konsep_beralamat(jenis, terpasang)
        while k is not None and k.induk is not None:
            induk = self.cari(k.modul, k.induk, (Konsep,))
            if induk.alamat in hasil:
                raise KesalahanTulisan(f"rantai induk berputar di {induk.alamat} (KONSEP-10)")
            hasil.append(induk.alamat)
            k = induk
        return hasil
