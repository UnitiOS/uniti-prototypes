"""Penilai: menghitung aturan pada (T, D), menurut bentuk/06-aturan-hitung.md.

Fakta dibaca menurut bentuk/01-fakta.md §2.5. Bagian hitung setiap operasi
ada di operasi.py; di sini operasi yang membaca fakta, memakai pengikat, atau
memanggil aturan lain.

Tidak dapat dihitung adalah pengecualian, sehingga ia menular dengan
sendirinya (HITUNG-30), dan bagian yang tidak dihitung tidak pernah
menimbulkannya. Urutan hitung adalah urutan tulisan, dari kiri; anggota
kumpulan yang tidak berurutan dihitung menurut pemecah seri (HITUNG-52).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field, replace

from . import operasi as op
from .baca import (
    Aturan, Dengan, Dua, Jika, JenisNilai, Khusus, Konsep, KumpulanTulis,
    Misalkan, Modul, Nama, Panggil, PanggilBantu, Pengikat, RekamanTulis,
    Satu, Sifat, Tetap, Titik, tulis,
)
from .nilai import (
    KOSONG, UTC, Angka, BelumDiatur, Hal, KesalahanTulisan, Kumpulan, Pilihan,
    Rekaman, Rentang, Teks, TidakDapatDihitung, adalah_waktu, berujung,
    URUTAN_ALASAN, besaran, ke_saat, satuan as baca_satuan,
)
from .susunan import Susunan

# Sifat dasar jenis, milik bentuk (02 §2.1).
JENIS = "standar/jenis"

RAGAM = ("pernyataan", "penggantian", "pengakhiran", "koreksi", "penarikan",
         "penghitaman")
BERNILAI = ("pernyataan", "penggantian", "koreksi")  # FAKTA-2


# --- Fakta --------------------------------------------------------------------

@dataclass(frozen=True)
class Aksi:
    """Aksi yang mencatat fakta, dengan asal-usulnya (01 §2.4)."""

    dicatat: dt.datetime
    pelaku: Hal
    penyetuju: object = KOSONG
    sumber: str = "contoh"


@dataclass(eq=False)
class Fakta:
    hal: Hal
    sifat: str
    nilai: object
    berlaku: object
    dicatat: dt.datetime
    aksi: Aksi
    ragam: str = "pernyataan"
    sasaran: Fakta | None = None
    label: str | None = None
    urutan: int = 0

    def __repr__(self) -> str:
        return self.label or f"{self.hal!r}.{self.sifat.rpartition('/')[2]}#{self.urutan}"


class Gudang:
    """Fakta-fakta yang tercatat. Fakta tidak pernah diubah (FAKTA-3)."""

    def __init__(self, fakta: list[Fakta] = (), zona_baku: dt.timezone = UTC):
        self.fakta = list(fakta)
        self.zona_baku = zona_baku
        self._indeks: dict[tuple[Hal, str], list[Fakta]] = {}
        for f in self.fakta:
            self._indeks.setdefault((f.hal, f.sifat), []).append(f)

    def tambah(self, fakta: list[Fakta]) -> Gudang:
        return Gudang(self.fakta + list(fakta), self.zona_baku)

    def hal_hal(self) -> list[Hal]:
        """Setiap hal yang punya fakta jenis, menurut urutan tulisannya."""
        hasil: dict[Hal, None] = {}
        for f in self.fakta:
            if f.sifat == JENIS:
                hasil[f.hal] = None
        return list(hasil)

    def saat(self, t: object) -> dt.datetime:
        return ke_saat(t, self.zona_baku)

    def _paling_lambat(self, a: object, b: object) -> bool:
        a, b = op._seragam(a, b, self.zona_baku)
        return a <= b

    def berlaku(self, hal: Hal, sifat: str, T: object, D: dt.datetime,
                satu: bool = False) -> list[Fakta]:
        """Fakta yang berlaku pada T, menurut yang diketahui per D
        (01 §2.5, FAKTA-17). Urut menurut waktu berlaku dan waktu dicatat.

        Sifat yang satu nilainya dibaca sebagai satu garis waktu; sifat yang
        banyak nilainya, termasuk jenis, dibaca per nilai (keputusan 0053)."""
        diketahui = [f for f in self._indeks.get((hal, sifat), []) if f.dicatat <= D]
        dibuang = {id(f.sasaran) for f in diketahui if f.ragam in ("koreksi", "penarikan")}
        sisa = [f for f in diketahui if id(f) not in dibuang
                and self._paling_lambat(f.berlaku, T)]
        if satu:
            garis = [f for f in sisa if f.ragam in BERNILAI or f.ragam == "pengakhiran"]
            if not garis:
                return []
            kunci = lambda f: (self.saat(f.berlaku), f.dicatat)
            akhir = max(kunci(f) for f in garis)
            # Dua nilai pada waktu berlaku dan waktu dicatat yang sama hanya
            # mungkin dari satu aksi; pemanggilnya menolaknya (FAKTA-14).
            return [f for f in garis if kunci(f) == akhir and f.ragam in BERNILAI]
        diakhiri = set()
        for g in sisa:
            # Koreksi mengambil tempat sasarannya sepenuhnya: koreksi atas
            # sebuah penggantian juga mengganti sasaran penggantian itu.
            asal = _tempat(g)
            if asal.ragam in ("penggantian", "pengakhiran"):
                diakhiri.add(id(_tempat(asal.sasaran)))
        hasil = [f for f in sisa if f.ragam in BERNILAI and id(_tempat(f)) not in diakhiri]
        return sorted(hasil, key=lambda f: (self.saat(f.berlaku), f.dicatat, f.urutan))

    def dihitamkan(self, f: Fakta, D: dt.datetime) -> bool:
        return any(g.sasaran is f and g.ragam == "penghitaman" and g.dicatat <= D
                   for g in self._indeks.get((f.hal, f.sifat), []))

    def nilai(self, f: Fakta, D: dt.datetime) -> object:
        """Nilai fakta yang berlaku. Nilai yang dihitamkan tidak bisa dipakai
        (01 §2.5 langkah 4)."""
        if self.dihitamkan(f, D):
            raise TidakDapatDihitung("dihitamkan", f"nilai {f!r} sudah dihitamkan")
        return f.nilai

    def riwayat(self, hal: Hal, sifat: str, r: Rentang, D: dt.datetime) -> Kumpulan:
        """`riwayat(x.s, dalam: r)`: setiap nilai dengan rentang berlakunya,
        dipotong ke r, berurutan menurut waktu (06 §2.5). Hanya untuk sifat
        yang satu nilainya."""
        diketahui = [f for f in self._indeks.get((hal, sifat), []) if f.dicatat <= D]
        titik = [r.mulai, r.selesai] + [f.berlaku for f in diketahui]
        if any(isinstance(t, dt.datetime) for t in titik):
            titik = [self.saat(t) for t in titik]
        mulai, selesai, berlaku = titik[0], titik[1], titik[2:]
        titik = sorted({mulai} | {t for t in berlaku if mulai < t < selesai})
        potongan: list[tuple[object, object, list[Fakta]]] = []
        for i, t in enumerate(titik):
            akhir = titik[i + 1] if i + 1 < len(titik) else selesai
            fakta = self.berlaku(hal, sifat, t, D, satu=True)
            if potongan and [id(f) for f in potongan[-1][2]] == [id(f) for f in fakta]:
                potongan[-1] = (potongan[-1][0], akhir, fakta)
            else:
                potongan.append((t, akhir, fakta))
        return Kumpulan(tuple(
            Rekaman({"nilai": self.nilai(f, D), "rentang": Rentang(a, b)})
            for a, b, fakta in potongan for f in fakta), True)


def _paling_atas(gagal: list[TidakDapatDihitung]) -> None:
    """Bila ada yang gagal, laporkan macam alasan yang paling atas di 06 §2.9."""
    if gagal:
        raise min(gagal, key=lambda e: URUTAN_ALASAN.index(e.macam))


def _tempat(f: Fakta) -> Fakta:
    """Koreksi mengambil tempat sasarannya: penggantian dan pengakhiran atas
    sasaran itu berlaku juga untuk koreksinya (01 §2.5 langkah 3)."""
    while f.ragam == "koreksi" and f.sasaran is not None:
        f = f.sasaran
    return f


# --- Penilai ------------------------------------------------------------------

@dataclass(frozen=True)
class Ling:
    """Lingkungan sebuah ungkapan: waktu berlaku, modul tempat namanya
    dicari, hal yang ditanya, nama antara, dan aturan yang sedang dihitung."""

    T: object
    modul: Modul
    ini: object = None
    nama: dict = field(default_factory=dict)
    aturan: Aturan | None = None


class _Tunda:
    """Nilai `misalkan` atau argumen bantu, dihitung saat pertama dipakai
    (HITUNG-51).

    Ungkapannya milik aturan yang menulisnya, jadi dihitung dengan tumpukan
    aturan saat ia ditulis, bukan saat dipakai. Tanpa itu,
    `kalikan(b.komponen.bahan_dasar, …)` yang dipakai di dalam `kalikan`
    terbaca sebagai `kalikan` memakai dirinya sendiri (HITUNG-12).
    """

    def __init__(self, penilai: Penilai, ungkapan: object, ling: Ling):
        self.penilai, self.ungkapan, self.ling = penilai, ungkapan, ling
        self.tumpukan = list(penilai._tumpukan)
        self.selesai = False
        self.hasil: object = None
        self.gagal: TidakDapatDihitung | None = None

    def paksa(self) -> object:
        if not self.selesai:
            simpan, self.penilai._tumpukan = self.penilai._tumpukan, list(self.tumpukan)
            try:
                self.hasil = self.penilai.nilai(self.ungkapan, self.ling)
            except TidakDapatDihitung as e:
                self.gagal = e
            finally:
                self.penilai._tumpukan = simpan
            self.selesai = True
        if self.gagal is not None:
            raise self.gagal
        return self.hasil


def _dipaksa(args: list) -> list:
    return [x.paksa() if isinstance(x, _Tunda) else x for x in args]


class Penilai:
    """Menghitung ungkapan dengan fakta yang diketahui per D.

    `aksi` dan `sebelum` hanya diisi saat syarat diperiksa: `sebelum` adalah
    penilai yang sama tanpa fakta aksi itu (06 §2.12).
    """

    def __init__(self, susunan: Susunan, terpasang: list[Modul], gudang: Gudang,
                 D: dt.datetime, *, aksi: Aksi | None = None,
                 sebelum: Penilai | None = None):
        self.susunan = susunan
        self.terpasang = terpasang
        self.gudang = gudang
        self.D = D
        self.zona = gudang.zona_baku
        self.aksi = aksi
        self.sebelum = sebelum
        self._tumpukan: list[tuple[Aturan, object, list]] = []

    # Hal dan jenis

    def jenis(self, hal: Hal, T: object) -> list[Fakta]:
        return self.gudang.berlaku(hal, JENIS, T, self.D)

    def adalah(self, hal: Hal, konsep: str, T: object) -> bool:
        return any(self.susunan.adalah(f.nilai, konsep, self.terpasang)
                   for f in self.jenis(hal, T))

    def _kunci_seri(self, f: Fakta) -> tuple:
        """Pemecah seri (06 §2.6): waktu berlaku fakta jenis yang paling awal
        pada T, waktu dicatatnya, lalu identitas hal. Di contoh, identitas
        diurutkan menurut nama setempat (BUKTI-31)."""
        return (self.gudang.saat(f.berlaku), f.dicatat, f.hal.identitas)

    def seri(self, hal: Hal, T: object) -> tuple:
        jenis = self.jenis(hal, T)
        if not jenis:
            raise BelumDiatur(f"pemecah seri untuk {hal!r}, yang tidak punya jenis pada {T}")
        return self._kunci_seri(jenis[0])

    def hal_dari(self, konsep: str, T: object) -> list[Hal]:
        """Hal yang fakta jenisnya berlaku pada T dan tergolong ke konsep
        itu atau turunannya (06 §2.7), urut menurut pemecah seri."""
        hasil = []
        for h in self.gudang.hal_hal():
            jenis = self.jenis(h, T)
            if any(self.susunan.adalah(f.nilai, konsep, self.terpasang) for f in jenis):
                # Hal dengan dua jenis memakai fakta jenis yang paling awal,
                # apa pun konsep yang ditanya (06 §2.6).
                hasil.append((self._kunci_seri(jenis[0]), h))
        return [h for _, h in sorted(hasil, key=lambda p: p[0])]

    # Membaca sifat

    def baca(self, hal: Hal, nama: str, args: list | None, T: object, modul: Modul,
             tanya: bool = False) -> object:
        """`x.s` untuk sebuah hal: sifat yang dicatat, sifat hitungan, atau
        bantu (lampiran A §2.5)."""
        isi = self.susunan.cari(modul, nama, (Sifat, Aturan))
        if isinstance(isi, Sifat):
            if args is not None:
                raise KesalahanTulisan(f"sifat {nama} tidak punya parameter")
            return self.nilai_sifat(hal, isi, T)
        if isi.macam not in ("hitungan", "bantu") or isi.konsep is None:
            raise KesalahanTulisan(f"{nama} bukan sifat, sifat hitungan, atau bantu sebuah konsep")
        if tanya and isi.macam == "bantu":
            raise KesalahanTulisan(f"bantu {nama} tidak boleh dibaca sebagai sifat (HITUNG-7)")
        if isi.macam != "bantu":  # hanya argumen bantu yang ditunda (HITUNG-51)
            args = _dipaksa(args or [])
        return self.hitung(isi, hal, args or [], T)

    def nilai_sifat(self, hal: Hal, sifat: Sifat, T: object) -> object:
        fakta = self.gudang.berlaku(hal, sifat.alamat, T, self.D, satu=not sifat.jenis.banyak)
        nilai = [self.gudang.nilai(f, self.D) for f in fakta]
        if sifat.jenis.banyak:
            return Kumpulan(tuple(nilai), False)
        if len(nilai) > 1:
            raise KesalahanTulisan(
                f"{hal!r}.{sifat.nama} punya {len(nilai)} nilai pada {T}, padahal "
                f"sifatnya satu nilai: {fakta} (FAKTA-14)")
        return nilai[0] if nilai else KOSONG

    # Menghitung aturan

    def hitung(self, aturan: Aturan, hal: object, args: list, T: object) -> object:
        """Hasil sebuah aturan untuk sebuah hal, pada T (06 §2.3)."""
        if len(args) != len(aturan.parameter):
            raise KesalahanTulisan(
                f"{aturan.alamat} memerlukan {len(aturan.parameter)} parameter, diberi {len(args)}")
        if aturan.konsep is not None:
            konsep = self.susunan.cari(aturan.modul, aturan.konsep, (Konsep,))
            if not self.adalah(hal, konsep.alamat, T):  # HITUNG-54
                return KOSONG
        if hal is None and any(a is aturan for a, _, _ in self._tumpukan):
            raise KesalahanTulisan(f"bantu tanpa konsep {aturan.nama} memakai "
                                   f"dirinya sendiri (HITUNG-12)")
        for i, (a, h, p) in enumerate(self._tumpukan):
            if a is aturan and h == hal and _dipaksa(p) == _dipaksa(args):
                rantai = [repr(x[1]) for x in self._tumpukan[i:]] + [repr(hal)]
                raise TidakDapatDihitung("putaran", f"{aturan.alamat}: {' → '.join(rantai)}")
        self._tumpukan.append((aturan, hal, args))
        try:
            ling = Ling(T, aturan.modul, hal, dict(zip(aturan.parameter, args)), aturan)
            return self._periksa_hasil(aturan, self.nilai(aturan.ungkapan, ling))
        except TidakDapatDihitung as e:
            e.letak.append(f"{aturan.alamat}, hal {hal!r}, T {T}")
            raise
        finally:
            self._tumpukan.pop()

    def _periksa_hasil(self, aturan: Aturan, x: object) -> object:
        if aturan.macam == "syarat":
            return op.ya_tidak(x, f"syarat {aturan.nama}")
        if aturan.macam == "sumbangan":
            return x
        return self._periksa_jenis(aturan.hasil, x, aturan.alamat,
                                   akhir=aturan.macam == "hitungan")

    def _periksa_jenis(self, jenis: JenisNilai, x: object, untuk: str, akhir: bool) -> object:
        """Hasil sesuai kartunya (HITUNG-8, HITUNG-24). Untuk sifat hitungan,
        juga HITUNG-21 dan arah (06 §2.10)."""
        if x is KOSONG:
            return x
        if jenis.banyak:
            if not isinstance(x, Kumpulan):
                raise KesalahanTulisan(f"{untuk}: hasilnya {op._jenis(x)}, padahal banyak nilai")
            return Kumpulan(tuple(self._periksa_satu(jenis, m, untuk, akhir)
                                  for m in x.anggota), False)
        return self._periksa_satu(jenis, x, untuk, akhir)

    def _periksa_satu(self, jenis: JenisNilai, x: object, untuk: str, akhir: bool) -> object:
        j = jenis.jenis
        if j == "tanggal":
            cocok = isinstance(x, dt.date) and not isinstance(x, dt.datetime)
        elif j == "saat":
            cocok = isinstance(x, dt.datetime)
        else:
            cocok = isinstance(x, {"teks": Teks, "angka": Angka, "ya_tidak": bool,
                                   "pilihan": Pilihan, "rujukan": Hal, "kumpulan": Kumpulan,
                                   "rekaman": Rekaman, "rentang": Rentang}[j])
        if not cocok:
            raise KesalahanTulisan(f"{untuk}: hasilnya {op._jenis(x)}, padahal kartunya {j} (HITUNG-8)")
        if j != "angka" or jenis.arah is None:
            return x
        if jenis.besaran is None:
            if not x.satuan.murni:
                raise KesalahanTulisan(f"{untuk}: hasil {x} bersatuan, padahal tanpa besaran")
        elif x.satuan.murni:
            if x.nilai == 0:  # HITUNG-55
                raise TidakDapatDihitung("satuan tidak cocok", f"{untuk}: hasilnya nol tanpa "
                                         f"satuan, padahal kartunya berbesaran")
            raise KesalahanTulisan(f"{untuk}: hasil {x} tanpa satuan, padahal berbesaran (HITUNG-24)")
        elif besaran(x.satuan) != jenis.besaran:
            raise KesalahanTulisan(f"{untuk}: satuan {x.satuan} tidak sesuai besarannya (HITUNG-24)")
        if akhir and not berujung(x.nilai):
            raise TidakDapatDihitung("perlu dibulatkan", f"{untuk}: {x} tidak berujung (HITUNG-21)")
        if akhir and jenis.arah == "tanpa_arah" and x.nilai < 0:
            raise TidakDapatDihitung("melanggar arah", f"{untuk}: {x} negatif, padahal tanpa arah")
        return x

    # Ungkapan

    def nilai(self, n: object, ling: Ling) -> object:
        if isinstance(n, Tetap):
            return n.nilai
        if isinstance(n, Nama):
            return self._nama(n, ling)
        if isinstance(n, Khusus):
            return self._khusus(n, ling)
        if isinstance(n, Titik):
            return self._titik(n, ling)
        if isinstance(n, Panggil):
            return getattr(self, "_op_" + n.nama)(n, ling)
        if isinstance(n, PanggilBantu):
            return self._bantu(n, ling)
        if isinstance(n, Satu):
            x = self.nilai(n.x, ling)
            return op.negatif(x) if n.op == "−" else op.bukan(x)
        if isinstance(n, Dua):
            return self._dua(n, ling)
        if isinstance(n, Jika):
            pilih = op.ya_tidak(self.nilai(n.syarat, ling), "jika")
            return self.nilai(n.maka if pilih else n.selain, ling)
        if isinstance(n, Dengan):
            return op.dengan(self.nilai(n.rekaman, ling), n.nama, self.nilai(n.nilai, ling))
        if isinstance(n, Misalkan):
            return self._misalkan(n, ling)
        if isinstance(n, RekamanTulis):
            return Rekaman({k: self.nilai(v, ling) for k, v in n.bagian})
        if isinstance(n, KumpulanTulis):
            return Kumpulan(tuple(self.nilai(a, ling) for a in n.anggota), True)
        raise KesalahanTulisan(f"tidak bisa dihitung di tempat ini: {tulis(n)}")

    def _dua(self, n: Dua, ling: Ling) -> object:
        if n.op in ("dan", "atau"):  # sisi kanan hanya bila perlu (06 §2.5)
            kiri = op.ya_tidak(self.nilai(n.a, ling), n.op)
            if kiri == (n.op == "atau"):
                return kiri
            return op.ya_tidak(self.nilai(n.b, ling), n.op)
        a, b = self.nilai(n.a, ling), self.nilai(n.b, ling)
        z = self.zona
        if n.op == "+":
            return op.tambah(a, b, z)
        if n.op == "−":
            return op.kurang(a, b, z)
        if n.op == "×":
            return op.kali(a, b)
        if n.op == "÷":
            return op.bagi(a, b)
        if n.op == "dalam":
            return op.dalam(a, b, z)
        return op.banding(n.op, a, b, z)

    def _nama(self, n: Nama, ling: Ling) -> object:
        """Nama antara, lalu pilihan, lalu satuan (lampiran A §2.5)."""
        pilihan = self.susunan.pilihan(ling.modul, n.nama)
        if n.nama in ling.nama:
            if pilihan is not None:
                raise KesalahanTulisan(f"nama antara {n.nama} sama dengan nama pilihan (TULIS-11)")
            x = ling.nama[n.nama]
            return x.paksa() if isinstance(x, _Tunda) else x
        if pilihan is not None:
            return pilihan
        try:
            s = baca_satuan(n.nama)
        except KesalahanTulisan:
            raise KesalahanTulisan(f"baris {n.nomor}: nama tidak dikenal: {n.nama}") from None
        return op.satuan_sebagai_pilihan(s)

    def _khusus(self, n: Khusus, ling: Ling) -> object:
        if n.kata == "T":
            return ling.T
        if n.kata == "ini":
            if ling.ini is None:
                raise KesalahanTulisan("ini hanya ada di aturan untuk sebuah konsep")
            return ling.ini
        if n.kata == "aksi_ini":
            self._hanya_syarat(ling, "aksi_ini")
            return Rekaman({"pelaku": self.aksi.pelaku, "penyetuju": self.aksi.penyetuju})
        return self._sumbangan(ling)

    def _hanya_syarat(self, ling: Ling, kata: str) -> None:
        if ling.aturan is None or ling.aturan.macam != "syarat":
            raise KesalahanTulisan(f"{kata} hanya boleh dipakai di syarat (HITUNG-40)")
        if self.aksi is None:
            raise KesalahanTulisan(f"{kata} hanya terbaca saat aksi diperiksa")

    def _titik(self, n: Titik, ling: Ling) -> object:
        x = self.nilai(n.dasar, ling)
        if x is KOSONG:
            return KOSONG
        if isinstance(x, Hal):
            args = None if n.argumen is None else [_Tunda(self, a, ling) for a in n.argumen]
            return self.baca(x, n.nama, args, ling.T, ling.modul)
        if n.argumen is not None:
            raise KesalahanTulisan(f"{tulis(n)}: hanya sifat hitungan dan bantu yang berparameter")
        return op.bagian(x, n.nama)

    def _bantu(self, n: PanggilBantu, ling: Ling) -> object:
        aturan = self.susunan.cari(ling.modul, n.nama, (Aturan,))
        if aturan.macam != "bantu" or aturan.konsep is not None:
            raise KesalahanTulisan(f"baris {n.nomor}: {n.nama}(…) bukan bantu tanpa konsep")
        return self.hitung(aturan, None, [_Tunda(self, a, ling) for a in n.argumen], ling.T)

    def _misalkan(self, n: Misalkan, ling: Ling) -> object:
        """`misalkan` dihitung hanya saat dipakai, seperti cabang `jika`
        yang tidak terpilih (HITUNG-51)."""
        nama = dict(ling.nama)
        while isinstance(n, Misalkan):
            nama[n.nama] = _Tunda(self, n.nilai, replace(ling, nama=dict(nama)))
            n = n.tubuh
        return self.nilai(n, replace(ling, nama=nama))

    def _ikat(self, p: Pengikat, ling: Ling, *nilai: object) -> object:
        nama = dict(ling.nama)
        nama.update(zip(p.nama, nilai))
        return self.nilai(p.tubuh, replace(ling, nama=nama))

    def _anggota(self, n: Panggil, ling: Ling, pengikat: Pengikat | None,
                 pakai_nilai: bool = False) -> tuple[Kumpulan, list]:
        """Anggota kumpulan, setelah pengikatnya dihitung. Kumpulan yang tidak
        berurutan dan anggotanya bukan hal tidak punya urutan hitung: semua
        anggotanya dihitung, dan bila beberapa gagal, yang dilaporkan adalah
        macam alasan yang paling atas di 06 §2.9 (keputusan 0054)."""
        k = op._kumpulan(self.nilai(n.biasa[0], ling), n.nama)
        tanpa_urutan = not k.berurutan and not all(isinstance(m, Hal) for m in k.anggota)
        if pengikat is None:
            nilai = list(k.anggota)
        elif not tanpa_urutan:
            nilai = [self._ikat(pengikat, ling, m) for m in k.anggota]
        else:
            nilai, gagal = [], []
            for m in k.anggota:
                try:
                    nilai.append(self._ikat(pengikat, ling, m))
                except TidakDapatDihitung as e:
                    gagal.append(e)
            _paling_atas(gagal)
        if pakai_nilai and tanpa_urutan and any(x is KOSONG for x in nilai):
            raise TidakDapatDihitung("nilai kosong", f"nilai kosong dipakai untuk {n.nama}")
        return k, nilai

    def _pengikat_kedua(self, n: Panggil) -> Pengikat | None:
        if len(n.biasa) > 1 and isinstance(n.biasa[1], Pengikat):
            return n.biasa[1]
        return None

    def _sumbangan(self, ling: Ling) -> Kumpulan:
        """Hasil semua sumbangan untuk `ini`, dari modul yang terpasang
        (06 §2.11). Tidak berurutan."""
        hitungan = ling.aturan
        if hitungan is None or hitungan.macam != "hitungan" or not hitungan.terbuka:
            raise KesalahanTulisan("sumbangan hanya di aturan sifat hitungan terbuka (HITUNG-49)")
        hasil, gagal = [], []
        for m in self.terpasang:
            for s in m.isi.values():
                if isinstance(s, Aturan) and s.macam == "sumbangan" \
                        and self._tujuan(s) is hitungan:
                    try:
                        x = self.hitung(s, ling.ini, [], ling.T)
                        hasil.append(self._periksa_jenis(hitungan.hasil, x, s.alamat, akhir=False))
                    except TidakDapatDihitung as e:
                        gagal.append(e)
        _paling_atas(gagal)  # sumbangan tidak punya urutan hitung
        return Kumpulan(tuple(hasil), False)

    def _tujuan(self, s: Aturan) -> Aturan:
        konsep = self.susunan.cari(s.modul, s.ke[0], (Konsep,))
        tujuan = self.susunan.cari(s.modul, s.ke[1], (Aturan,))
        if tujuan.macam != "hitungan" or not tujuan.terbuka:
            raise KesalahanTulisan(f"{s.alamat} menyumbang ke {tujuan.alamat}, yang bukan "
                                   f"sifat hitungan terbuka (HITUNG-32)")
        if self.susunan.cari(tujuan.modul, tujuan.konsep, (Konsep,)) is not konsep:
            raise KesalahanTulisan(f"{s.alamat}: {tujuan.nama} bukan milik {konsep.nama}")
        return tujuan

    # Operasi (06 §2.5). Bentuk panggilannya sudah diperiksa pembaca.

    def _op_semua(self, n: Panggil, ling: Ling) -> Kumpulan:
        konsep = self.susunan.cari(ling.modul, n.biasa[0].nama, (Konsep,))
        hal = self.hal_dari(konsep.alamat, ling.T)
        p = self._pengikat_kedua(n)
        if p is not None:
            hal = [h for h in hal if op.ya_tidak(self._ikat(p, ling, h), "semua")]
        return Kumpulan(tuple(hal), False)

    def _op_satu(self, n, ling):
        return op.satu(self.nilai(n.biasa[0], ling))

    def _op_banyaknya(self, n, ling):
        return op.banyaknya(self.nilai(n.biasa[0], ling))

    def _op_ada(self, n, ling):
        return op.ada(self.nilai(n.biasa[0], ling))

    def _op_satuan(self, n, ling):
        return op.satuan(self.nilai(n.biasa[0], ling))

    def _op_sebelum(self, n, ling):
        self._hanya_syarat(ling, "sebelum")
        if self.sebelum is None:
            raise KesalahanTulisan("sebelum(…) tidak boleh di dalam sebelum(…)")
        return self.sebelum.nilai(n.biasa[0], ling)

    def _op_tiap(self, n, ling):
        k, nilai = self._anggota(n, ling, n.biasa[1])
        return Kumpulan(tuple(nilai), k.berurutan)

    def _op_gabung(self, n, ling):
        k, nilai = self._anggota(n, ling, n.biasa[1])
        return op.gabung(nilai, k.berurutan)

    def _op_kelompokkan(self, n, ling):
        k, kunci = self._anggota(n, ling, n.arg("menurut"))
        return op.kelompokkan(list(zip(k.anggota, kunci)), k.berurutan, self.zona)

    def _op_jumlah(self, n, ling):
        return op.jumlah(self._anggota(n, ling, self._pengikat_kedua(n), True)[1])

    def _dua_atau_kumpulan(self, n: Panggil, ling: Ling) -> list:
        if len(n.biasa) == 2 and not isinstance(n.biasa[1], Pengikat):
            return [self.nilai(n.biasa[0], ling), self.nilai(n.biasa[1], ling)]
        return self._anggota(n, ling, self._pengikat_kedua(n), True)[1]

    def _op_terkecil(self, n, ling):
        return op.terkecil(self._dua_atau_kumpulan(n, ling), self.zona)

    def _op_terbesar(self, n, ling):
        return op.terbesar(self._dua_atau_kumpulan(n, ling), self.zona)

    def _op_semua_benar(self, n, ling):
        return op.semua_benar(self._anggota(n, ling, n.biasa[1], True)[1])

    def _op_ada_yang(self, n, ling):
        return op.ada_yang(self._anggota(n, ling, n.biasa[1], True)[1])

    def _op_pangkat(self, n, ling):
        return op.pangkat(self.nilai(n.biasa[0], ling), self.nilai(n.biasa[1], ling))

    def _op_kelipatan_bawah(self, n, ling):
        return op.kelipatan_bawah(self.nilai(n.biasa[0], ling), self.nilai(n.arg("ke"), ling))

    def _op_rentang(self, n, ling):
        return op.rentang(self.nilai(n.biasa[0], ling), self.nilai(n.biasa[1], ling), self.zona)

    def _op_irisan(self, n, ling):
        return op.irisan(self.nilai(n.biasa[0], ling), self.nilai(n.biasa[1], ling), self.zona)

    def _op_tambah_akhir(self, n, ling):
        return op.tambah_akhir(self.nilai(n.biasa[0], ling), self.nilai(n.biasa[1], ling))

    def _op_pada(self, n, ling):
        """Bila waktunya rentang, dibaca pada awalnya (06 §2.7)."""
        t = op.isi(self.nilai(n.biasa[0], ling), "pada")
        if isinstance(t, Rentang):
            t = t.mulai
        if not adalah_waktu(t):
            raise KesalahanTulisan(f"pada memerlukan waktu atau rentang, bukan {op._jenis(t)}")
        return self.nilai(n.biasa[1], replace(ling, T=t))

    def _op_selisih(self, n, ling):
        return op.selisih(self.nilai(n.biasa[0], ling), self.nilai(n.biasa[1], ling),
                          n.biasa[2].satuan, self.zona)

    def _op_lama(self, n, ling):
        return op.lama(self.nilai(n.biasa[0], ling), n.biasa[1].satuan, self.zona)

    def _op_deret(self, n, ling):
        return op.deret(self.nilai(n.biasa[0], ling), self.nilai(n.arg("langkah"), ling), self.zona)

    def _op_riwayat(self, n, ling):
        """Hanya untuk sifat yang dicatat (06 §2.7). Setiap anggota adalah
        rekaman `{nilai, rentang}`."""
        x_s = n.biasa[0]
        x = self.nilai(x_s.dasar, ling)
        r = op._rentang(self.nilai(n.arg("dalam"), ling), "riwayat")
        if x_s.argumen is not None:
            raise KesalahanTulisan("riwayat hanya untuk sifat yang dicatat (06 §2.7)")
        if x is KOSONG:
            raise BelumDiatur("riwayat dari rujukan yang kosong")
        if not isinstance(x, Hal):
            raise KesalahanTulisan(f"riwayat memerlukan sifat sebuah hal, bukan {op._jenis(x)}")
        sifat = self.susunan.cari(ling.modul, x_s.nama, (Sifat, Aturan))
        if not isinstance(sifat, Sifat):
            raise KesalahanTulisan("riwayat hanya untuk sifat yang dicatat (06 §2.7)")
        if sifat.jenis.banyak:
            raise BelumDiatur("riwayat sifat yang banyak nilainya: urutan nilai pada waktu yang sama")
        return self.gudang.riwayat(x, sifat.alamat, r, self.D)

    def _op_ubah(self, n, ling):
        return op.ubah(self.nilai(n.biasa[0], ling), n.arg("ke").satuan)

    def _op_tidak_dapat_dihitung(self, n, ling):
        teks = self.nilai(n.biasa[0], ling)
        if not isinstance(teks, Teks):
            raise KesalahanTulisan("tidak_dapat_dihitung memerlukan teks keterangan")
        raise TidakDapatDihitung("dinyatakan aturan", teks.isi)

    def _op_lipat(self, n, ling):
        """Tingkat 2. Kumpulan yang tidak berurutan wajib menyebut `urut`
        (HITUNG-18); kunci yang berupa hal, dan anggota yang seri, diurutkan
        dengan pemecah seri (06 §2.6)."""
        k = op._kumpulan(self.nilai(n.biasa[0], ling), "lipat")
        urut = n.arg("urut")
        if urut is not None:
            pasangan = [(m, self._ikat(urut, ling, m)) for m in k.anggota]
            anggota = op.urutkan(
                pasangan, k.berurutan,
                lambda h: self.seri(h, ling.T) if isinstance(h, Hal) else None, self.zona)
        elif not k.berurutan:
            raise KesalahanTulisan("lipat atas kumpulan yang tidak berurutan wajib menyebut urut (HITUNG-18)")
        else:
            anggota = list(k.anggota)
        keadaan = self.nilai(n.arg("awal"), ling)
        for m in anggota:
            keadaan = self._ikat(n.arg("langkah"), ling, keadaan, m)
        return keadaan
