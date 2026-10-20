"""Pembaca notasi acuan, menurut lampiran/A-tata-tulis.md.

Pembaca mengubah tulisan menjadi susunan: modul, kartu, aturan, dan contoh,
dengan ungkapan aturan sebagai pohon. Arti setiap nama (sifat yang mana,
pilihan yang mana) ditentukan kemudian oleh penilai, karena bergantung pada
modul yang dipakai (lampiran A §2.5).

Tulisan yang tidak sesuai tata tulis menimbulkan KesalahanTulisan, beserta
nomor barisnya.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .nilai import (
    BESARAN, NAMA_BULAN, Angka, KesalahanTulisan, Satuan, Teks, bilangan,
    satuan, waktu,
)


# --- Kata kunci (lampiran A §2.5) -------------------------------------------

# Bentuk panggilan setiap operasi (lampiran A §2.7, TULIS-15). Untuk setiap
# operasi: bentuk-bentuk argumen biasa yang sah, dan argumen bernama menurut
# urutannya, masing-masing dengan macam dan apakah wajib. Macam argumen:
#   u   ungkapan
#   p   pengikat dengan satu nama
#   p2  pengikat dengan dua nama
#   k   nama konsep
#   s   satuan
BENTUK: dict[str, tuple[tuple[str, ...], dict[str, tuple[str, bool]]]] = {
    "semua": (("k", "k p"), {}),
    "satu": (("u",), {}),
    "banyaknya": (("u",), {}),
    "ada": (("u",), {}),
    "satuan": (("u",), {}),
    "sebelum": (("u",), {}),
    "tiap": (("u p",), {}),
    "gabung": (("u p",), {}),
    "kelompokkan": (("u",), {"menurut": ("p", True)}),
    "jumlah": (("u", "u p"), {}),
    "terkecil": (("u", "u p", "u u"), {}),
    "terbesar": (("u", "u p", "u u"), {}),
    "semua_benar": (("u p",), {}),
    "ada_yang": (("u p",), {}),
    "pangkat": (("u u",), {}),
    "kelipatan_bawah": (("u",), {"ke": ("u", True)}),
    "rentang": (("u u",), {}),
    "irisan": (("u u",), {}),
    "pada": (("u u",), {}),
    "tambah_akhir": (("u u",), {}),
    "selisih": (("u u s",), {}),
    "lama": (("u s",), {}),
    "deret": (("u",), {"langkah": ("u", True)}),
    "riwayat": (("u",), {"dalam": ("u", True)}),
    "ubah": (("u",), {"ke": ("s", True)}),
    "tidak_dapat_dihitung": (("u",), {}),
    "lipat": (("u",), {"urut": ("p", False), "awal": ("u", True),
                       "langkah": ("p2", True)}),
}

KHUSUS = frozenset({"ini", "T", "aksi_ini", "sumbangan"})

KATA_KUNCI = KHUSUS | frozenset({
    "ya", "tidak", "jika", "maka", "selain", "itu", "dan", "atau", "bukan",
    "dalam", "misalkan", "dengan",
}) | frozenset(BENTUK)

PERBANDINGAN = frozenset({"=", "≠", "<", "≤", ">", "≥", "dalam"})


# --- Pohon ungkapan ----------------------------------------------------------

@dataclass(frozen=True)
class Tetap:
    """Nilai tetap (lampiran A §2.3)."""
    nilai: object


@dataclass(frozen=True)
class Nama:
    """Nama tanpa titik: nama antara, pilihan, atau satuan (§2.5)."""
    nama: str
    nomor: int = field(default=0, compare=False)


@dataclass(frozen=True)
class Khusus:
    """`ini`, `T`, `aksi_ini`, atau `sumbangan`."""
    kata: str


@dataclass(frozen=True)
class Titik:
    """`x.s`, atau `x.s(…)` untuk sifat hitungan dan bantu berparameter."""
    dasar: object
    nama: str
    argumen: tuple | None = None


@dataclass(frozen=True)
class Pengikat:
    """`x: u`, atau `(a, k): u` (§2.7)."""
    nama: tuple[str, ...]
    tubuh: object


@dataclass(frozen=True)
class SatuanTulis:
    """Satuan di tempat satuan: argumen ketiga `selisih`, dan sebagainya."""
    satuan: Satuan


@dataclass(frozen=True)
class Panggil:
    """Panggilan operasi, dengan argumen biasa dan argumen bernama."""
    nama: str
    biasa: tuple
    bernama: tuple[tuple[str, object], ...]
    nomor: int = field(default=0, compare=False)

    def arg(self, nama: str, bawaan: object = None) -> object:
        return dict(self.bernama).get(nama, bawaan)


@dataclass(frozen=True)
class PanggilBantu:
    """Panggilan bantu tanpa konsep: `kalikan(daftar, 2)`."""
    nama: str
    argumen: tuple
    nomor: int = field(default=0, compare=False)


@dataclass(frozen=True)
class Satu:
    """Operasi satu sisi: `−` di depan, atau `bukan`."""
    op: str
    x: object


@dataclass(frozen=True)
class Dua:
    """Operasi dua sisi: hitung, perbandingan, `dalam`, `dan`, `atau`."""
    op: str
    a: object
    b: object


@dataclass(frozen=True)
class Jika:
    syarat: object
    maka: object
    selain: object


@dataclass(frozen=True)
class Dengan:
    rekaman: object
    nama: str
    nilai: object


@dataclass(frozen=True)
class Misalkan:
    nama: str
    nilai: object
    tubuh: object


@dataclass(frozen=True)
class RekamanTulis:
    bagian: tuple[tuple[str, object], ...]


@dataclass(frozen=True)
class KumpulanTulis:
    anggota: tuple


def tulis(n: object) -> str:
    """Pohon ditulis kembali dengan kurung lengkap, untuk uji dan pesan."""
    if isinstance(n, Tetap):
        x = n.nilai
        if isinstance(x, bool):
            return "ya" if x else "tidak"
        if isinstance(x, Teks):
            return '"' + x.isi.replace('"', '""') + '"' + (f"@{x.bahasa}" if x.bahasa else "")
        return str(x)
    if isinstance(n, Nama):
        return n.nama
    if isinstance(n, Khusus):
        return n.kata
    if isinstance(n, Titik):
        args = "" if n.argumen is None else "(" + ", ".join(map(tulis, n.argumen)) + ")"
        return f"{tulis(n.dasar)}.{n.nama}{args}"
    if isinstance(n, Pengikat):
        nama = n.nama[0] if len(n.nama) == 1 else "(" + ", ".join(n.nama) + ")"
        return f"{nama}: {tulis(n.tubuh)}"
    if isinstance(n, SatuanTulis):
        return str(n.satuan)
    if isinstance(n, Panggil):
        semua = [tulis(a) for a in n.biasa] + [f"{k}: {tulis(v)}" for k, v in n.bernama]
        return f"{n.nama}({', '.join(semua)})"
    if isinstance(n, PanggilBantu):
        return f"{n.nama}({', '.join(map(tulis, n.argumen))})"
    if isinstance(n, Satu):
        return f"({n.op} {tulis(n.x)})"
    if isinstance(n, Dua):
        return f"({tulis(n.a)} {n.op} {tulis(n.b)})"
    if isinstance(n, Jika):
        return f"(jika {tulis(n.syarat)} maka {tulis(n.maka)} selain itu {tulis(n.selain)})"
    if isinstance(n, Dengan):
        return f"({tulis(n.rekaman)} dengan {n.nama} = {tulis(n.nilai)})"
    if isinstance(n, Misalkan):
        return f"(misalkan {n.nama} = {tulis(n.nilai)}; {tulis(n.tubuh)})"
    if isinstance(n, RekamanTulis):
        return "{" + ", ".join(f"{k}: {tulis(v)}" for k, v in n.bagian) + "}"
    if isinstance(n, KumpulanTulis):
        return "[" + ", ".join(map(tulis, n.anggota)) + "]"
    raise TypeError(n)


# --- Baris (lampiran A §2.2) -------------------------------------------------

@dataclass(frozen=True)
class Baris:
    nomor: int
    jorok: int
    isi: str


def _buang_catatan(teks: str) -> str:
    """`#` memulai catatan sampai akhir baris, kecuali di dalam teks."""
    dalam_petik = False
    for i, c in enumerate(teks):
        if c == '"':
            dalam_petik = not dalam_petik
        elif c == "#" and not dalam_petik:
            return teks[:i]
    return teks


def baris_baris(teks: str) -> list[Baris]:
    """Baris-baris yang berisi, tanpa catatan. Baris kosong dilewati."""
    hasil = []
    for nomor, mentah in enumerate(teks.splitlines(), 1):
        if "\t" in mentah:
            raise KesalahanTulisan(f"baris {nomor}: tab tidak dipakai (§2.2)")
        isi = _buang_catatan(mentah).rstrip()
        if not isi.strip():
            continue
        jorok = len(isi) - len(isi.lstrip(" "))
        hasil.append(Baris(nomor, jorok, isi.strip()))
    return hasil


_PAGAR = re.compile(r"^(`{3,}|~{3,})\s*(\S*)\s*$")


def dari_markdown(teks: str) -> str:
    """Hanya blok kode bertanda `uniti` yang dibaca (§2.10, TULIS-21).

    Baris lain dikosongkan, supaya nomor baris tetap sama dengan berkasnya.
    """
    keluar = []
    pagar = None
    dibaca = False
    for baris in teks.splitlines():
        m = _PAGAR.match(baris.strip())
        if pagar is None and m:
            pagar, dibaca = m.group(1), m.group(2) == "uniti"
            keluar.append("")
        elif pagar is not None and m and m.group(1).startswith(pagar[0]) \
                and len(m.group(1)) >= len(pagar) and not m.group(2):
            pagar, dibaca = None, False
            keluar.append("")
        else:
            keluar.append(baris if dibaca else "")
    return "\n".join(keluar)


# --- Token -------------------------------------------------------------------

@dataclass(frozen=True)
class Token:
    macam: str          # nilai, nama, simbol, baris, akhir
    teks: str
    nilai: object = None
    nomor: int = 0


_BAGIAN_NAMA = r"[A-Za-z_][A-Za-z0-9_]*(?:-[A-Za-z0-9]+)*[²³]?"
_NAMA = re.compile(rf"{_BAGIAN_NAMA}(?:[/·]{_BAGIAN_NAMA})*")
_ANGKA = re.compile(r"\d+(?:\.\d+)*(?:,\d+)?%?")
_SESUDAH_ANGKA = re.compile(rf" +({_BAGIAN_NAMA}(?:[/·]{_BAGIAN_NAMA})*)")
_ZONA = r"(?:WITA|WIB|WIT|UTC(?:[+−]\d{1,2}(?:\.\d{2})?)?)"
_WAKTU = re.compile(
    rf"(\d{{1,2}}) ([A-Za-z]+) (\d{{4}})(?!\d)"
    rf"(?: \d{{2}}\.\d{{2}}(?:\.\d{{2}})?(?!\d)(?: {_ZONA})?)?")
_TEKS = re.compile(r'"((?:[^"]|"")*)"(?:@([A-Za-z]+(?:-[A-Za-z0-9]+)*))?')
_SIMBOL = frozenset("()[]{},:.+−×÷=≠<≤>≥")


def _token_baris(isi: str, nomor: int, zona_baku) -> list[Token]:
    hasil: list[Token] = []
    i = 0
    while i < len(isi):
        c = isi[i]
        if c == " ":
            i += 1
            continue
        if c == '"':
            m = _TEKS.match(isi, i)
            if not m:
                raise KesalahanTulisan(f"baris {nomor}: tanda petik tidak ditutup")
            nilai = Teks(m.group(1).replace('""', '"'), m.group(2))
            hasil.append(Token("nilai", m.group(), nilai, nomor))
            i = m.end()
        elif c.isdigit():
            m = _WAKTU.match(isi, i)
            if m and m.group(2).lower() in NAMA_BULAN:
                hasil.append(Token("nilai", m.group(), waktu(m.group(), zona_baku), nomor))
                i = m.end()
                continue
            m = _ANGKA.match(isi, i)
            teks = m.group()
            nilai: object = Angka(bilangan(teks))
            i = m.end()
            m2 = _SESUDAH_ANGKA.match(isi, i)
            if m2 and not teks.endswith("%"):
                kata = m2.group(1)
                kepala = re.match(r"[A-Za-z_][A-Za-z0-9_]*", kata).group()
                if kepala.lower() in NAMA_BULAN:
                    raise KesalahanTulisan(
                        f"baris {nomor}: tanggal tanpa tahun: {teks} {kata} (TULIS-6)")
                if kepala not in KATA_KUNCI:
                    nilai = Angka(nilai.nilai, satuan(kata))
                    teks = f"{teks} {kata}"
                    i = m2.end()
            hasil.append(Token("nilai", teks, nilai, nomor))
        elif c.isalpha() or c == "_":
            m = _NAMA.match(isi, i)
            hasil.append(Token("nama", m.group(), None, nomor))
            i = m.end()
        elif c in _SIMBOL:
            hasil.append(Token("simbol", c, None, nomor))
            i += 1
        elif c == "-":
            raise KesalahanTulisan(
                f"baris {nomor}: tanda hubung bukan tanda kurang; tulis − (TULIS-4)")
        else:
            raise KesalahanTulisan(f"baris {nomor}: huruf {c!r} tidak dikenal (TULIS-4)")
    return hasil


def token_token(baris: list[Baris], zona_baku=None) -> list[Token]:
    """Token dari beberapa baris, dengan token `baris` di antara baris."""
    hasil: list[Token] = []
    for k, b in enumerate(baris):
        if k:
            hasil.append(Token("baris", "↵", None, b.nomor))
        hasil.extend(_token_baris(b.isi, b.nomor, zona_baku))
    hasil.append(Token("akhir", "akhir tulisan", None, baris[-1].nomor if baris else 0))
    return hasil


# --- Pengurai ungkapan (lampiran A §2.6, §2.7, §2.11) -----------------------

_NAMA_ANTARA = re.compile(r"^[a-z][a-z0-9_]*$")


class _Pengurai:
    def __init__(self, token: list[Token]):
        self.token = token
        self.pos = 0
        self.kedalaman = 0
        # Kedalaman kurung tempat setiap `misalkan` yang sedang dibaca: di
        # kedalaman itu, pindah baris mengakhiri ungkapannya (§2.6).
        self.batas: list[int] = []

    # Membaca token

    def _baris_terlihat(self) -> bool:
        return bool(self.batas) and self.batas[-1] == self.kedalaman

    def _lihat_i(self, ke: int = 0) -> tuple[Token, int]:
        i, n = self.pos, 0
        while True:
            t = self.token[i]
            if t.macam == "baris" and not self._baris_terlihat():
                i += 1
                continue
            if n == ke or t.macam == "akhir":
                return t, i
            n += 1
            i += 1

    def _lihat(self, ke: int = 0) -> Token:
        return self._lihat_i(ke)[0]

    def _ambil(self) -> Token:
        t, i = self._lihat_i()
        if t.macam != "akhir":
            self.pos = i + 1
        if t.macam == "simbol":
            if t.teks in "([{":
                self.kedalaman += 1
            elif t.teks in ")]}":
                self.kedalaman -= 1
        return t

    def _adalah(self, teks: str, ke: int = 0) -> bool:
        t = self._lihat(ke)
        return t.macam in ("simbol", "nama") and t.teks == teks

    def _salah(self, t: Token, pesan: str) -> KesalahanTulisan:
        return KesalahanTulisan(f"baris {t.nomor}, dekat {t.teks!r}: {pesan}")

    def _harap(self, teks: str) -> Token:
        t = self._ambil()
        if not (t.macam in ("simbol", "nama") and t.teks == teks):
            raise self._salah(t, f"seharusnya {teks!r}")
        return t

    def _kata(self) -> str:
        """Nama apa pun, termasuk kata kunci: nama sesudah titik, nama
        bagian rekaman (§2.5)."""
        t = self._ambil()
        if t.macam != "nama":
            raise self._salah(t, "seharusnya sebuah nama")
        return t.teks

    def _nama_antara(self) -> str:
        t = self._ambil()
        if t.macam != "nama" or not _NAMA_ANTARA.match(t.teks):
            raise self._salah(t, "seharusnya nama antara: huruf kecil, angka, garis bawah")
        if t.teks in KATA_KUNCI:
            raise self._salah(t, "kata kunci tidak boleh menjadi nama antara (TULIS-10)")
        return t.teks

    # Tata tulis ringkas (§2.11)

    def ungkapan(self) -> object:
        t, i = self._lihat_i()
        if t.macam == "nama" and t.teks == "misalkan":
            if i > 0 and self.token[i - 1].macam != "baris":
                raise self._salah(t, "misalkan WAJIB menempati barisnya sendiri (TULIS-14)")
            self._ambil()
            nama = self._nama_antara()
            self._harap("=")
            self.batas.append(self.kedalaman)
            nilai = self.pilih()
            akhir = self._ambil()
            self.batas.pop()
            if akhir.macam != "baris":
                raise self._salah(akhir, "misalkan WAJIB menempati barisnya sendiri, "
                                         "dan diikuti hasilnya (TULIS-14)")
            return Misalkan(nama, nilai, self.ungkapan())
        return self.pilih()

    def pilih(self) -> object:
        if self._adalah("jika"):
            self._ambil()
            syarat = self.ungkapan()
            self._harap("maka")
            maka = self.ungkapan()
            if not (self._adalah("selain") and self._adalah("itu", 1)):
                raise self._salah(self._lihat(), "jika WAJIB memakai selain itu (TULIS-13)")
            self._ambil()
            self._ambil()
            return Jika(syarat, maka, self.ungkapan())
        return self.ganti()

    def ganti(self) -> object:
        x = self.atau()
        while self._adalah("dengan"):
            self._ambil()
            nama = self._kata()
            self._harap("=")
            x = Dengan(x, nama, self.atau())
        return x

    def atau(self) -> object:
        x = self.dan()
        while self._adalah("atau"):
            self._ambil()
            x = Dua("atau", x, self.dan())
        return x

    def dan(self) -> object:
        x = self.sangkal()
        while self._adalah("dan"):
            self._ambil()
            x = Dua("dan", x, self.sangkal())
        return x

    def sangkal(self) -> object:
        if self._adalah("bukan"):
            self._ambil()
            return Satu("bukan", self.sangkal())
        return self.banding()

    def _banding_berikut(self) -> bool:
        t = self._lihat()
        return t.macam in ("simbol", "nama") and t.teks in PERBANDINGAN

    def banding(self) -> object:
        a = self.tambah()
        if self._banding_berikut():
            op = self._ambil().teks
            b = self.tambah()
            if self._banding_berikut():
                raise self._salah(self._lihat(), "perbandingan tidak boleh berantai (TULIS-12)")
            return Dua(op, a, b)
        return a

    def tambah(self) -> object:
        x = self.kali()
        while self._adalah("+") or self._adalah("−"):
            op = self._ambil().teks
            x = Dua(op, x, self.kali())
        return x

    def kali(self) -> object:
        x = self.negatif()
        while self._adalah("×") or self._adalah("÷"):
            op = self._ambil().teks
            x = Dua(op, x, self.negatif())
        return x

    def negatif(self) -> object:
        if self._adalah("−"):
            self._ambil()
            return Satu("−", self.negatif())
        return self.pasca()

    def pasca(self) -> object:
        x = self.dasar()
        while self._adalah("."):
            self._ambil()
            nama = self._kata()
            argumen = None
            if self._adalah("("):
                self._ambil()
                argumen = tuple(self._daftar(")"))
            x = Titik(x, nama, argumen)
        return x

    def _daftar(self, tutup: str) -> list[object]:
        hasil = []
        if not self._adalah(tutup):
            hasil.append(self.ungkapan())
            while self._adalah(","):
                self._ambil()
                hasil.append(self.ungkapan())
        self._harap(tutup)
        return hasil

    def dasar(self) -> object:
        t = self._ambil()
        if t.macam == "nilai":
            return Tetap(t.nilai)
        if t.macam == "nama":
            if t.teks in ("ya", "tidak"):
                return Tetap(t.teks == "ya")
            if t.teks in KHUSUS:
                return Khusus(t.teks)
            if t.teks in BENTUK:
                return self._panggil(t)
            if t.teks in KATA_KUNCI:
                raise self._salah(t, "kata kunci tidak di tempatnya")
            if self._adalah("("):
                self._ambil()
                return PanggilBantu(t.teks, tuple(self._daftar(")")), t.nomor)
            return Nama(t.teks, t.nomor)
        if t.teks == "(":
            x = self.ungkapan()
            self._harap(")")
            return x
        if t.teks == "{":
            bagian: list[tuple[str, object]] = []
            if not self._adalah("}"):
                while True:
                    nama = self._kata()
                    if nama in dict(bagian):
                        raise self._salah(t, f"bagian {nama!r} ditulis dua kali")
                    self._harap(":")
                    bagian.append((nama, self.ungkapan()))
                    if not self._adalah(","):
                        break
                    self._ambil()
            self._harap("}")
            return RekamanTulis(tuple(bagian))
        if t.teks == "[":
            return KumpulanTulis(tuple(self._daftar("]")))
        raise self._salah(t, "seharusnya nilai, nama, atau kurung")

    # Panggilan operasi (§2.7)

    def _awal_pengikat(self) -> bool:
        if self._lihat().macam == "nama" and self._adalah(":", 1):
            return True
        return (self._adalah("(") and self._lihat(1).macam == "nama"
                and self._adalah(",", 2) and self._lihat(3).macam == "nama"
                and self._adalah(")", 4) and self._adalah(":", 5))

    def _pengikat(self, dua: bool) -> Pengikat:
        if dua:
            self._harap("(")
            nama = (self._nama_antara(),)
            self._harap(",")
            nama += (self._nama_antara(),)
            self._harap(")")
        else:
            nama = (self._nama_antara(),)
        self._harap(":")
        return Pengikat(nama, self.ungkapan())

    def _panggil(self, t: Token) -> Panggil:
        bentuk_biasa, bentuk_bernama = BENTUK[t.teks]
        self._harap("(")
        biasa: list[object] = []
        bernama: list[tuple[str, object]] = []
        if not self._adalah(")"):
            while True:
                kata = self._lihat()
                if kata.macam == "nama" and self._adalah(":", 1) and kata.teks in bentuk_bernama:
                    self._ambil()
                    self._ambil()
                    macam = bentuk_bernama[kata.teks][0]
                    if macam in ("p", "p2"):
                        nilai = self._pengikat(macam == "p2")
                    elif macam == "s":
                        nama = self._ambil()
                        if nama.macam != "nama":
                            raise self._salah(nama, f"{kata.teks}: seharusnya sebuah nama")
                        nilai = SatuanTulis(satuan(nama.teks))
                    else:
                        nilai = self.ungkapan()
                    bernama.append((kata.teks, nilai))
                elif bernama:
                    raise self._salah(kata, "argumen biasa ditulis sebelum argumen bernama (§2.7)")
                elif self._awal_pengikat():
                    biasa.append(self._pengikat(self._adalah("(")))
                else:
                    biasa.append(self.ungkapan())
                if not self._adalah(","):
                    break
                self._ambil()
        self._harap(")")
        return _periksa_bentuk(t, biasa, bernama)


def _cocok(macam: str, arg: object) -> bool:
    if macam == "p":
        return isinstance(arg, Pengikat) and len(arg.nama) == 1
    if macam in ("k", "s"):
        return isinstance(arg, Nama)
    return not isinstance(arg, Pengikat)


def _periksa_bentuk(t: Token, biasa: list, bernama: list) -> Panggil:
    """TULIS-15: setiap panggilan mengikuti bentuk panggilannya."""
    bentuk_biasa, bentuk_bernama = BENTUK[t.teks]
    salah = KesalahanTulisan(
        f"baris {t.nomor}: {t.teks}(…) tidak mengikuti bentuk panggilannya (TULIS-15)")
    for bentuk in bentuk_biasa:
        macam = bentuk.split()
        if len(macam) == len(biasa) and all(_cocok(m, a) for m, a in zip(macam, biasa)):
            break
    else:
        raise salah
    biasa = [SatuanTulis(satuan(a.nama)) if m == "s" else a for m, a in zip(macam, biasa)]
    nama = [n for n, _ in bernama]
    urutan = [n for n in bentuk_bernama if n in nama]
    wajib = [n for n, (_, w) in bentuk_bernama.items() if w]
    if nama != urutan or any(n not in nama for n in wajib):
        raise salah
    if t.teks == "riwayat" and not isinstance(biasa[0], Titik):
        raise KesalahanTulisan(f"baris {t.nomor}: riwayat memerlukan x.s (TULIS-15)")
    return Panggil(t.teks, tuple(biasa), tuple(bernama), t.nomor)


def urai(baris: list[Baris], zona_baku=None) -> object:
    """Mengurai satu ungkapan dari baris-barisnya.

    `zona_baku` hanya diberikan di dalam contoh; di dalam aturan, saat wajib
    menyebut zonanya (TULIS-7).
    """
    p = _Pengurai(token_token(baris, zona_baku))
    hasil = p.ungkapan()
    t = p._ambil()
    if t.macam != "akhir":
        raise p._salah(t, "ungkapan seharusnya sudah selesai")
    return hasil


def urai_teks(teks: str, zona_baku=None, nomor: int = 0) -> object:
    """Mengurai ungkapan satu baris, misalnya pertanyaan di contoh."""
    return urai([Baris(nomor, 0, teks.strip())], zona_baku)


# --- Modul, kartu, dan aturan (lampiran A §2.8) ------------------------------

JENIS_NILAI = frozenset({"teks", "angka", "ya_tidak", "tanggal", "saat", "pilihan", "rujukan"})
NILAI_ANTARA = frozenset({"kumpulan", "rekaman", "rentang"})
ARAH = frozenset({"bertambah", "berkurang", "tanpa_arah", "posisi"})


@dataclass(frozen=True)
class JenisNilai:
    """Jenis nilai di baris kepala sifat atau aturan."""
    jenis: str
    ke: str | None = None              # konsep yang dirujuk, atau daftar pilihan
    besaran: dict | None = None        # {uang: 1, lama_waktu: −1}
    arah: str | None = None
    banyak: bool = False

    def __hash__(self) -> int:
        return hash((self.jenis, self.ke, self.arah, self.banyak))


@dataclass
class Bagian:
    """Satu bagian kartu atau contoh: kata bagian, isi di barisnya, dan
    baris-baris lanjutannya yang lebih menjorok."""
    kata: str
    isi: str
    lanjutan: list[Baris]
    nomor: int

    def teks(self) -> str:
        return " ".join([self.isi] + [b.isi for b in self.lanjutan]).strip()


@dataclass(eq=False)
class Isi:
    nama: str
    modul: "Modul" = field(repr=False)
    nomor: int = 0
    # Jembatan di kartu (04 §2.1, 05 §2.5): (hubungan, alamat tujuan).
    jembatan: list[tuple[str, str]] = field(default_factory=list)
    # Bagian kartu seperti ditulis: (kata bagian, isi). Kosong di bentuk
    # ringkas (lampiran A §2.8).
    kartu: list[tuple[str, str]] = field(default_factory=list)
    ringkas: bool = False

    @property
    def alamat(self) -> str:
        return f"{self.modul.alamat}/{self.nama}"


@dataclass(eq=False)
class Konsep(Isi):
    induk: str | None = None


@dataclass(eq=False)
class Sifat(Isi):
    jenis: JenisNilai = None
    pribadi: bool | None = None


@dataclass(eq=False)
class Daftar(Isi):
    terbuka: bool = False
    kode: bool = False      # daftar kode: pilihannya kode dari standar luar
    pilihan: list[str] = field(default_factory=list)


@dataclass(eq=False)
class PilihanIsi(Isi):
    """Satu pilihan; `daftar` ditulis seperti di tulisan, dicari kemudian."""
    daftar: str = ""


@dataclass(eq=False)
class Aturan(Isi):
    macam: str = ""                    # hitungan, bantu, syarat, sumbangan
    konsep: str | None = None          # ditulis seperti di tulisan
    parameter: tuple[str, ...] = ()
    hasil: JenisNilai | None = None
    terbuka: bool | None = None
    ke: tuple[str, str] | None = None  # sumbangan: (konsep, sifat hitungan)
    ungkapan: object = None
    pesan: dict[str, str] = field(default_factory=dict)


@dataclass(eq=False)
class Contoh(Isi):
    bagian: list[Bagian] = field(default_factory=list)


@dataclass(eq=False)
class BerlakuUntuk:
    konsep: str
    sifat: list[tuple[str, bool]]
    modul: "Modul" = field(repr=False)


@dataclass(eq=False)
class Modul:
    alamat: str
    versi: str
    pakai: list[tuple[str, str]] = field(default_factory=list)
    isi: dict[str, Isi] = field(default_factory=dict)
    berlaku: list[BerlakuUntuk] = field(default_factory=list)

    @property
    def nama_lengkap(self) -> str:
        return f"{self.alamat}@{self.versi}"

    def tambah(self, isi: Isi) -> None:
        if isi.nama in self.isi:  # ALAMAT-3
            raise KesalahanTulisan(
                f"baris {isi.nomor}: nama {isi.nama!r} sudah dipakai di {self.alamat}")
        self.isi[isi.nama] = isi

    def __repr__(self) -> str:
        return self.nama_lengkap


def _bagian_bagian(badan: list[Baris]) -> list[Bagian]:
    """Baris dengan jorok terkecil memulai bagian baru; baris yang lebih
    menjorok melanjutkan bagian sebelumnya (§2.8)."""
    if not badan:
        return []
    dasar = badan[0].jorok
    hasil: list[Bagian] = []
    for b in badan:
        if b.jorok < dasar:
            raise KesalahanTulisan(f"baris {b.nomor}: jorok tidak sejajar")
        if b.jorok == dasar:
            kata, _, isi = b.isi.partition(" ")
            hasil.append(Bagian(kata, isi.strip(), [], b.nomor))
        else:
            hasil[-1].lanjutan.append(b)
    return hasil


def _besaran(teks: str, nomor: int) -> dict[str, int]:
    peta: dict[str, int] = {}
    tanda = 1
    for i, bagian in enumerate(re.split(r"(/|·)", teks.strip())):
        if i % 2:
            tanda = -1 if bagian == "/" else 1
            continue
        p = 1
        if bagian and bagian[-1] in "²³":
            p = 2 if bagian[-1] == "²" else 3
            bagian = bagian[:-1]
        if bagian not in BESARAN:
            raise KesalahanTulisan(f"baris {nomor}: besaran tidak dikenal: {bagian}")
        peta[bagian] = peta.get(bagian, 0) + tanda * p
    return {k: p for k, p in peta.items() if p}


_JENIS = re.compile(
    r"^([a-z_]+)(?: ([A-Za-z0-9_/-]+))?(?: \(([^)]*)\))?((?:, [a-z_]+)*)$")


def _jenis(teks: str, nomor: int, antara: bool) -> tuple[JenisNilai, list[str]]:
    """`angka (uang/lama_waktu, posisi)`, `rujukan Pihak, banyak`, … beserta
    tanda sesudahnya: `banyak`, `terbuka`, `tertutup`."""
    m = _JENIS.match(teks.strip())
    if not m:
        raise KesalahanTulisan(f"baris {nomor}: jenis nilai tidak terbaca: {teks!r}")
    jenis, ke, kurung, tanda = m.groups()
    tanda = [t.strip() for t in tanda.split(",") if t.strip()]
    if jenis not in JENIS_NILAI and not (antara and jenis in NILAI_ANTARA):
        raise KesalahanTulisan(f"baris {nomor}: jenis nilai tidak dikenal: {jenis}")
    if (jenis in ("rujukan", "pilihan")) != (ke is not None):
        raise KesalahanTulisan(f"baris {nomor}: {jenis} {'memerlukan' if ke is None else 'tanpa'} nama")
    besaran = arah = None
    if kurung is not None:
        if jenis != "angka":
            raise KesalahanTulisan(f"baris {nomor}: besaran dan arah hanya untuk angka (KONSEP-5)")
        isi = [x.strip() for x in kurung.split(",")]
        arah = isi[-1]
        if arah not in ARAH or len(isi) > 2:
            raise KesalahanTulisan(f"baris {nomor}: arah tidak dikenal: {kurung}")
        if len(isi) == 2:
            besaran = _besaran(isi[0], nomor)
    elif jenis == "angka" and not antara:
        raise KesalahanTulisan(f"baris {nomor}: angka wajib menyebut arah (KONSEP-5)")
    banyak = "banyak" in tanda
    for t in tanda:
        if t not in ("banyak", "terbuka", "tertutup"):
            raise KesalahanTulisan(f"baris {nomor}: tanda tidak dikenal: {t}")
    return JenisNilai(jenis, ke, besaran, arah, banyak), tanda


_MODUL = re.compile(r"^([a-z0-9-]+/[a-z0-9-]+)@(\S+)$")
JEMBATAN = ("sama_persis", "lebih_luas", "lebih_sempit", "mirip")
_ALAMAT_ISI = re.compile(r"^[a-z0-9-]+/[a-z0-9-]+/[A-Za-z][A-Za-z0-9_]*$")
_NAMA_PILIHAN = re.compile(r"^[a-z][a-z0-9_]*$")
_KODE = re.compile(r"^[A-Za-z0-9]+$")  # kode dari standar luar, persis
_IRI = re.compile(r"^[a-z][a-z0-9+.-]*://\S+$")
_KEPALA = {
    "konsep": re.compile(r"^konsep ([A-Z][A-Za-z0-9]*)$"),
    "sifat": re.compile(r"^sifat ([a-z][a-z0-9_]*) : (.+)$"),
    "daftar": re.compile(r"^daftar ([A-Z][A-Za-z0-9]*), (terbuka|tertutup|kode)$"),
    "pilihan": re.compile(r"^pilihan ([a-z][a-z0-9_]*) ke (\S+)$"),
    "berlaku": re.compile(r"^berlaku untuk (\S+):$"),
    "aturan": re.compile(
        r"^(hitungan|bantu|syarat) (?:(\S+)\.)?([a-z][a-z0-9_]*)"
        r"(?:\(([^)]*)\))?(?: : (.+))?$"),
    "sumbangan": re.compile(r"^sumbangan (\S+) ke (\S+)\.([a-z][a-z0-9_]*)$"),
    "contoh": re.compile(r"^contoh (\S+)$"),
}


def _isi_kartu(kartu: list[Bagian]) -> list[tuple[str, str]]:
    """Bagian kartu selain daftar pilihan dan ungkapan aturan."""
    return [(b.kata, b.teks()) for b in kartu if b.kata not in ("pilihan:", "aturan:")]


def _jembatan(kartu: list[Bagian]) -> list[tuple[str, str]]:
    """Bagian kartu `sama_persis ‹alamat›` dan sejenisnya (lampiran A §2.8).
    Tujuannya alamat isi Uniti, atau IRI lengkap untuk standar luar
    (HUBUNGAN-8)."""
    hasil = []
    for b in kartu:
        if b.kata in JEMBATAN:
            tujuan = b.teks()
            if not (_ALAMAT_ISI.match(tujuan) or _IRI.match(tujuan)):
                raise KesalahanTulisan(
                    f"baris {b.nomor}: jembatan menunjuk alamat lengkap atau IRI (HUBUNGAN-8)")
            hasil.append((b.kata, tujuan))
    return hasil


def _nama_di_modul(tulisan: str, modul: Modul, nomor: int) -> str:
    """Nama di baris kepala boleh ditulis dengan alamat lengkap."""
    if "/" not in tulisan:
        return tulisan
    alamat, _, nama = tulisan.rpartition("/")
    if alamat != modul.alamat:
        raise KesalahanTulisan(f"baris {nomor}: {tulisan} bukan milik modul {modul.alamat}")
    return nama


class _Pembaca:
    def __init__(self) -> None:
        self.modul: list[Modul] = []

    def baca(self, baris: list[Baris]) -> list[Modul]:
        k = 0
        while k < len(baris):
            kepala = baris[k]
            if kepala.jorok != 0:
                raise KesalahanTulisan(
                    f"baris {kepala.nomor}: setiap bagian dimulai tanpa spasi di depannya (§2.2)")
            k += 1
            badan = []
            while k < len(baris) and baris[k].jorok > 0:
                badan.append(baris[k])
                k += 1
            self._bagian(kepala, badan)
        return self.modul

    def _bagian(self, kepala: Baris, badan: list[Baris]) -> None:
        kata = kepala.isi.split()[0]
        if kata == "modul":
            m = _MODUL.match(kepala.isi[len("modul "):])
            if not m:
                raise KesalahanTulisan(f"baris {kepala.nomor}: modul ditulis alamat@versi (TULIS-16)")
            modul = Modul(m.group(1), m.group(2))
            for b in badan:
                m = _MODUL.match(b.isi[len("pakai "):]) if b.isi.startswith("pakai ") else None
                if not m:
                    raise KesalahanTulisan(
                        f"baris {b.nomor}: modul yang dipakai ditulis pakai alamat@versi (TULIS-16)")
                modul.pakai.append((m.group(1), m.group(2)))
            self.modul.append(modul)
            return
        if not self.modul:
            raise KesalahanTulisan(f"baris {kepala.nomor}: tulisan isi dimulai dengan modul (TULIS-16)")
        modul = self.modul[-1]
        isi = kepala.isi
        ringkas = isi.endswith(":") and kata in ("hitungan", "bantu", "syarat", "sumbangan")
        if ringkas:
            isi = isi[:-1].rstrip()
        jenis = {"hitungan": "aturan", "bantu": "aturan", "syarat": "aturan"}.get(kata, kata)
        pola = _KEPALA.get(jenis)
        m = pola.match(isi) if pola else None
        if not m:
            raise KesalahanTulisan(f"baris {kepala.nomor}: baris kepala tidak dikenal: {kepala.isi!r}")
        n = kepala.nomor
        if jenis == "konsep":
            kartu = _bagian_bagian(badan)
            induk = next((b.isi for b in kartu if b.kata == "induk"), None)
            modul.tambah(Konsep(m.group(1), modul, n, _jembatan(kartu), induk=induk,
                                kartu=_isi_kartu(kartu)))
        elif jenis == "sifat":
            jn, tanda = _jenis(m.group(2), n, antara=False)
            if set(tanda) - {"banyak"}:
                raise KesalahanTulisan(f"baris {n}: sifat tidak terbuka atau tertutup")
            bagian = _bagian_bagian(badan)
            kartu = {b.kata: b.teks() for b in bagian}
            pribadi = {"ya": True, "tidak": False}.get(kartu.get("pribadi"))
            modul.tambah(Sifat(m.group(1), modul, n, _jembatan(bagian), jenis=jn,
                               pribadi=pribadi, kartu=_isi_kartu(bagian)))
        elif jenis == "daftar":
            daftar = Daftar(m.group(1), modul, n, terbuka=m.group(2) == "terbuka",
                            kode=m.group(2) == "kode")
            pola = _KODE if daftar.kode else _NAMA_PILIHAN
            daftar.kartu = _isi_kartu(_bagian_bagian(badan))
            for b in _bagian_bagian(badan):
                if b.kata == "pilihan:":
                    for x in b.lanjutan:
                        if not pola.match(x.isi):
                            raise KesalahanTulisan(
                                f"baris {x.nomor}: {x.isi} bukan nama pilihan (ALAMAT-2)")
                        daftar.pilihan.append(x.isi)
            modul.tambah(daftar)
            for p in daftar.pilihan:
                modul.tambah(PilihanIsi(p, modul, n, daftar=daftar.nama))
        elif jenis == "pilihan":
            bagian = _bagian_bagian(badan)
            modul.tambah(PilihanIsi(m.group(1), modul, n, _jembatan(bagian),
                                    daftar=m.group(2), kartu=_isi_kartu(bagian)))
        elif jenis == "berlaku":
            sifat = []
            for b in _bagian_bagian(badan):
                if b.isi not in ("", "wajib") or b.lanjutan:
                    raise KesalahanTulisan(f"baris {b.nomor}: tulis nama sifat, lalu wajib bila wajib")
                sifat.append((b.kata, b.isi == "wajib"))
            modul.berlaku.append(BerlakuUntuk(m.group(1), sifat, modul))
        elif jenis == "aturan":
            self._aturan(modul, m, ringkas, badan, n)
        elif jenis == "sumbangan":
            aturan = Aturan(_nama_di_modul(m.group(1), modul, n), modul, n, macam="sumbangan",
                            ke=(m.group(2), m.group(3)))
            aturan.ungkapan, aturan.pesan = self._ungkapan(ringkas, badan, n)
            aturan.ringkas = ringkas
            modul.tambah(aturan)
        elif jenis == "contoh":
            modul.tambah(Contoh(_nama_di_modul(m.group(1), modul, n), modul, n,
                                bagian=_bagian_bagian(badan)))

    def _aturan(self, modul: Modul, m: re.Match, ringkas: bool, badan: list[Baris], n: int) -> None:
        macam, konsep, nama, parameter, hasil = m.groups()
        aturan = Aturan(nama, modul, n, macam=macam, konsep=konsep)
        if parameter is not None:
            aturan.parameter = tuple(p.strip() for p in parameter.split(","))
            for p in aturan.parameter:
                if not _NAMA_ANTARA.match(p) or p in KATA_KUNCI:  # TULIS-10
                    raise KesalahanTulisan(f"baris {n}: parameter {p!r} tidak sah")
        if macam == "syarat":
            if hasil is not None or parameter is not None or konsep is None:
                raise KesalahanTulisan(f"baris {n}: syarat ditulis syarat Konsep.nama")
        else:
            if hasil is None:
                raise KesalahanTulisan(f"baris {n}: {macam} wajib menyebut jenis hasilnya")
            aturan.hasil, tanda = _jenis(hasil, n, antara=macam == "bantu")
            if macam == "hitungan":
                if konsep is None:
                    raise KesalahanTulisan(f"baris {n}: sifat hitungan berlaku untuk satu konsep (HITUNG-4)")
                if len(set(tanda) & {"terbuka", "tertutup"}) != 1:
                    raise KesalahanTulisan(f"baris {n}: sifat hitungan terbuka atau tertutup (HITUNG-4)")
                aturan.terbuka = "terbuka" in tanda
            elif set(tanda) - {"banyak"}:
                raise KesalahanTulisan(f"baris {n}: bantu tidak terbuka atau tertutup")
        aturan.ungkapan, aturan.pesan = self._ungkapan(ringkas, badan, n)
        aturan.ringkas = ringkas
        if not ringkas:
            aturan.kartu = _isi_kartu(_bagian_bagian(badan))
        modul.tambah(aturan)

    def _ungkapan(self, ringkas: bool, badan: list[Baris], n: int) -> tuple[object, dict]:
        """Bentuk ringkas: badannya ungkapan. Bentuk lengkap: bagian kartu,
        dengan ungkapan di bawah `aturan:` (§2.8)."""
        if ringkas:
            if not badan:
                raise KesalahanTulisan(f"baris {n}: aturan tanpa ungkapan")
            return urai(badan), {}
        ungkapan = None
        pesan = {}
        for b in _bagian_bagian(badan):
            if b.kata == "aturan:":
                if b.isi or not b.lanjutan:
                    raise KesalahanTulisan(f"baris {b.nomor}: ungkapan ditulis di bawah aturan:")
                ungkapan = urai(b.lanjutan)
            elif b.kata.startswith("pesan."):
                pesan[b.kata[len("pesan."):]] = b.teks()
        if ungkapan is None:
            raise KesalahanTulisan(f"baris {n}: aturan tanpa ungkapan; tulis aturan: atau akhiri "
                                   f"baris kepala dengan :")
        return ungkapan, pesan


def baca(teks: str, *, markdown: bool = False) -> list[Modul]:
    """Membaca tulisan dalam notasi acuan menjadi modul-modul."""
    if markdown:
        teks = dari_markdown(teks)
    return _Pembaca().baca(baris_baris(teks))
