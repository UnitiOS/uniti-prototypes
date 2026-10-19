"""Pemeriksa independen untuk soal.md. Aritmetika pasti (Fraction) dan datetime."""
from fractions import Fraction as F
from datetime import date, timedelta
import math

Y = 2026


def d(day, month, year=Y):
    return date(year, month, day)


def hari(a, b):
    """Rentang 'a sampai b': a termasuk, b tidak."""
    out, x = [], a
    while x < b:
        out.append(x)
        x += timedelta(days=1)
    return out


def bulat_biasa(x, kelipatan=F(1)):
    """Ke kelipatan terdekat; tepat setengah menjauhi nol."""
    q = F(x) / kelipatan
    s = 1 if q >= 0 else -1
    q = abs(q)
    n = math.floor(q)
    if q - n >= F(1, 2):
        n += 1
    return s * n * kelipatan


def floor(x):
    return math.floor(F(x))


def rp(x):
    x = F(x)
    if x.denominator == 1:
        return f"{int(x):,}".replace(",", ".")
    return f"{x} (~{float(x):,.6f})"


hasil = []


def out(case, part, val, note=""):
    hasil.append((case, part, val, note))
    print(f"{case:4} | {part:40} | {val} | {note}")


# K1
ev = [(5_000_000, d(1, 10), d(1, 10)), (-1_200_000, d(3, 10), d(8, 10)),
      (750_000, d(5, 10), d(5, 10)), (-300_000, d(9, 10), d(9, 10))]
for p, T, D in [("a", d(6, 10), d(7, 10)), ("b", d(6, 10), d(8, 10)), ("c", d(10, 10), d(10, 10))]:
    s = sum(a for a, t, r in ev if t <= T and r <= D)
    out("K1", f"({p}) T={T} D={D}", rp(s))

# K2
kurs = [(d(1, 10), F(16200)), (d(5, 10), F(16300))]


def kurs_pada(t):
    k = None
    for mulai, v in kurs:
        if mulai <= t:
            k = v
    return k


jual = [(d(3, 10), 100, "USD"), (d(7, 10), 50, "USD"), (d(8, 10), 1_000_000, "IDR"), (d(30, 9), 10, "USD")]
for bln, label in [(10, "(a) Oktober"), (9, "(b) September")]:
    tot, ok = F(0), True
    for t, amt, cur in jual:
        if t.month != bln:
            continue
        if cur == "IDR":
            tot += amt
        else:
            k = kurs_pada(t)
            if k is None:
                ok = False
            else:
                tot += amt * k
    out("K2", label, rp(tot) if ok else "TIDAK BISA DIHITUNG (tak ada kurs 30 Sep)")
out("K2", "(b) alternatif: pakai kurs pertama 16.200", rp(10 * 16200))

# K3
for n, deb, kre in [(1, [1_110_000], [1_000_000, 110_000]), (2, [1_110_000], [1_000_000, 100_000])]:
    out("K3", f"Jurnal {n}", "sah" if sum(deb) == sum(kre) else "tidak sah",
        f"D {rp(sum(deb))} vs K {rp(sum(kre))}")

# K4
harga, umur = F(12_000_000), 36
per = floor(harga / umur)
jadwal = [per] * (umur - 1) + [int(harga) - per * (umur - 1)]
out("K4", "(a) bulan 1 / bulan 36", f"{rp(jadwal[0])} / {rp(jadwal[-1])}")
mulai_bln = [(2026 + (i // 12), (i % 12) + 1) for i in range(umur)]


def akum(jad, starts, T):
    return sum(a for a, (y, m) in zip(jad, starts) if date(y, m, 1) <= T)


a31m = akum(jadwal, mulai_bln, d(31, 3))
out("K4", "(b) akumulasi per 31 Mar", rp(a31m))
a30j = akum(jadwal, mulai_bln, d(30, 6))
out("K4", "(c) nilai buku per 30 Jun", rp(harga - a30j), f"akumulasi {rp(a30j)}")
out("K4", "alt (bulan yang sudah selesai): (b),(c)",
    f"{rp(2 * per)} ; {rp(harga - 5 * per)}", "bila 31 Mar/30 Jun dianggap belum menutup bulan itu")

# K5
biaya, luas = F(10_000_000), {"A": 120, "B": 80, "C": 100}
tl = sum(luas.values())
exact = {k: biaya * v / tl for k, v in luas.items()}
base = {k: floor(v) for k, v in exact.items()}
sisa = int(biaya) - sum(base.values())
for k in sorted(exact, key=lambda k: exact[k] - base[k], reverse=True)[:sisa]:
    base[k] += 1
out("K5", "A / B / C", " / ".join(rp(base[k]) for k in "ABC"), f"sisa {sisa} rupiah; eksak {[str(v) for v in exact.values()]}")

# K6
kontrak = F(10_000_000)
p6 = floor(kontrak / 12)
jad6 = [p6] * 11 + [int(kontrak) - 11 * p6]
st6 = [(2026 + ((1 + i) // 12), ((1 + i) % 12) + 1) for i in range(12)]
out("K6", "(a) bulan biasa / bulan terakhir", f"{rp(jad6[0])} / {rp(jad6[-1])}", f"bulan terakhir {st6[-1]}")
ak6 = akum(jad6, st6, d(30, 6))
out("K6", "(b) diakui per 30 Jun", rp(ak6))
out("K6", "(c) belum diakui per 30 Jun", rp(kontrak - ak6))

# P1
def tersedia(T, pakai_sewa=True):
    v = 10 if d(1, 10) <= T else 0
    v -= 3 if d(4, 10) <= T else 0
    if pakai_sewa and T in hari(d(5, 10), d(8, 10)):
        v -= 2
    return v


for T in [d(6, 10), d(9, 10)]:
    out("P1", f"tersedia per {T}", tersedia(T), f"tanpa modul sewa: {tersedia(T, False)}")

# P2 FIFO
lap = [[10, F(100_000)], [10, F(120_000)]]


def keluar_fifo(n):
    c = F(0)
    while n:
        q = min(n, lap[0][0])
        c += q * lap[0][1]
        lap[0][0] -= q
        n -= q
        if lap[0][0] == 0:
            lap.pop(0)
    return c


c7 = keluar_fifo(15)
c9 = keluar_fifo(3)
out("P2", "(a) HPP 7 Okt", rp(c7))
out("P2", "(b) HPP 9 Okt", rp(c9))
out("P2", "(c) total HPP per 10 Okt", rp(c7 + c9))
out("P2", "(d) nilai sisa per 10 Okt", rp(sum(q * h for q, h in lap)), f"{sum(q for q, _ in lap)} unit")

# P3 rata-rata bergerak
q, v, cogs = 0, F(0), F(0)
for i, (kind, n, h) in enumerate([("in", 10, 100_000), ("in", 10, 120_000), ("out", 15, None),
                                  ("in", 5, 130_000), ("out", 3, None)], 1):
    if kind == "in":
        q += n
        v += n * h
    else:
        c = v * n / q
        cogs += c
        v -= c
        q -= n
    out("P3", f"langkah {i} ({kind} {n})", f"unit {q}; nilai {rp(v)}; total HPP {rp(cogs)}")

# P4
for lab, stok in [("(a)", {d(20, 10): 5, d(21, 10): 5}), ("(b)", {d(20, 10): 5, d(21, 10): 1})]:
    gagal = [t for t in hari(d(20, 10), d(22, 10)) if stok[t] - 2 < 0]
    out("P4", lab, "ditolak, gagal " + ", ".join(map(str, gagal)) if gagal else "diterima")

# S1
out("S1", "total bayar", rp(50_000 * len(hari(d(6, 10), d(9, 10)))))

# S2
hs = hari(d(29, 10), d(3, 11))
tarif = lambda t: 60_000 if t >= d(1, 11) else 50_000
out("S2", "(A) tarif hari mulai", rp(tarif(hs[0]) * len(hs)), f"{len(hs)} hari")
out("S2", "(B) tarif per hari", rp(sum(tarif(t) for t in hs)))

# S3
ada = set(hari(d(10, 10), d(13, 10)))
for lab, a, b in [("(a) 12-14", 12, 14), ("(b) 13-15", 13, 15)]:
    irisan = ada & set(hari(d(a, 10), d(b, 10)))
    out("S3", lab, "bentrok " + str(sorted(irisan)) if irisan else "tidak bentrok")

# S4
def denda(n):
    return min(150_000, sum(10_000 if i <= 3 else 20_000 for i in range(1, n + 1)))


for n in (6, 12):
    out("S4", f"telat {n} hari", rp(denda(n)), f"sebelum plafon {rp(sum(10_000 if i <= 3 else 20_000 for i in range(1, n + 1)))}")

# G1
pkp = F(300_000_000)
lap_pajak = [(F(0), F(60_000_000), F(5, 100)), (F(60_000_000), F(250_000_000), F(15, 100)),
             (F(250_000_000), F(500_000_000), F(25, 100)), (F(500_000_000), None, F(30, 100))]
pajak = sum((min(pkp, hi if hi else pkp) - lo) * r for lo, hi, r in lap_pajak if pkp > lo)
out("G1", "pajak setahun", rp(pajak))

# G2
jam = [8, 10, 9, 8, 11]
lembur = sum(max(0, h - 8) for h in jam)
out("G2", "upah lembur", rp(lembur * F(3, 2) * 50_000), f"{lembur} jam lembur")
out("G2", "alt: hanya premi 0,5x", rp(lembur * F(1, 2) * 50_000))

# G3
gaji = sum(F(9_000_000 if t < d(16, 10) else 9_300_000, 31) for t in hari(d(1, 10), d(1, 11)))
out("G3", "gaji Oktober", rp(bulat_biasa(gaji)), f"eksak {gaji} = {float(gaji):.6f}")

# L1
biaya_nov = sum(F(300_000 if t < d(16, 11) else 600_000, 30) for t in hari(d(1, 11), d(1, 12)))
out("L1", "biaya Nov / kekurangan", f"{rp(biaya_nov)} / {rp(biaya_nov - 300_000)}")

# L2
n = 25_000
tag = 0 * min(n, 1000) + 5 * max(0, min(n, 10_000) - 1000) + 3 * max(0, n - 10_000)
out("L2", "tagihan", rp(tag))

# J1
nil = F(10_000_000) * F(101, 100) ** 12
out("J1", "nilai akhir", rp(bulat_biasa(nil)), f"eksak {float(nil):.10f}")

# J2
def bunga(akhir_excl):
    return sum((F(10_000_000) if t < d(11, 10) else F(8_000_000)) * F(12, 100) / 365
               for t in hari(d(1, 10), akhir_excl))


b31 = bunga(d(1, 11))
b30 = bunga(d(31, 10))
out("J2", "bunga Okt, 1..31 Okt (31 hari)", rp(bulat_biasa(b31)), f"eksak {b31} = {float(b31):.6f}")
out("J2", "bunga, '1-31' eksklusif (1..30 Okt)", rp(bulat_biasa(b30)), f"eksak {b30} = {float(b30):.6f}")

# J3
cic = {"C1": F(1_000_000), "C2": F(1_000_000), "C3": F(1_000_000)}
for lab, bayar in [("setelah bayar 1 (1.500.000)", 1_500_000), ("setelah bayar 2 (800.000)", 800_000)]:
    sisa_b = F(bayar)
    for k in ["C1", "C2", "C3"]:
        x = min(sisa_b, cic[k])
        cic[k] -= x
        sisa_b -= x
    out("J3", lab, ", ".join(f"{k} {rp(v)}" for k, v in cic.items()), f"lebih bayar {rp(sisa_b)}")

# C1
plafon = F(10_000_000)
bayar_kl = []
for kl in [5_000_000, 6_000_000, 3_000_000, 1_000_000]:
    b = min(F(kl) * F(8, 10), plafon)
    plafon -= b
    bayar_kl.append(b)
out("C1", "Feb / Mei / Agu / Okt", " / ".join(rp(b) for b in bayar_kl), f"total {rp(sum(bayar_kl))}")

# C2
w = [10, 25, 15, 40, 20]
ws = sorted(w)
out("C2", "rata-rata / median", f"{rp(F(sum(w), len(w)))} / {ws[len(ws) // 2]}", f"urut {ws}")

# E1
na = 85 * F(30, 100) + 78 * F(30, 100) + 90 * F(40, 100)
out("E1", "nilai akhir", rp(bulat_biasa(na)), f"eksak {na} = {float(na)}")

# E2
nil_e2 = {"Budi": F(88), "Ani": F(849, 10), "Citra": F(849, 10), "Dodi": F(70)}
out("E2", "peringkat", ", ".join(f"{k} {1 + sum(1 for v in nil_e2.values() if v > x)}" for k, x in nil_e2.items()))

# E3
pct = F(90, 96) * 100
out("E3", "persentase", f"{bulat_biasa(pct, F(1, 10))} -> {float(bulat_biasa(pct, F(1, 10)))}%", f"eksak {pct} = {float(pct)}")

# M1 / M2
bom = {"sepeda": {"rangka": 1, "roda": 2}, "rangka": {"pipa": 4}, "roda": {"ban": 1, "jari": 32}}


def ledak(item, n):
    if item not in bom:
        return {item: n}
    r = {}
    for c, k in bom[item].items():
        for b, v in ledak(c, n * k).items():
            r[b] = r.get(b, 0) + v
    return r


out("M1", "per sepeda", ledak("sepeda", 1))
out("M1", "10 sepeda", ledak("sepeda", 10))
dasar = {"pipa": 50_000, "ban": 80_000, "jari": 2_000}
rakit = {"roda": 20_000, "rangka": 100_000, "sepeda": 150_000}


def std(item):
    if item in dasar:
        return dasar[item]
    return rakit[item] + sum(k * std(c) for c, k in bom[item].items())


out("M2", "roda / rangka / sepeda", " / ".join(rp(std(x)) for x in ["roda", "rangka", "sepeda"]))

# O1
lang = {"Perusahaan": 5, "Penjualan": 10, "Gudang": 15, "TokoA": 25, "TokoB": 30}
anak = {"Perusahaan": ["Penjualan", "Gudang"], "Penjualan": ["TokoA", "TokoB"]}
tot = lambda u: lang[u] + sum(tot(c) for c in anak.get(u, []))
out("O1", "Penjualan / Perusahaan (juta)", f"{tot('Penjualan')} / {tot('Perusahaan')}")

# O2
jab = {"Sari": "manajer", "Budi": "staf"}


def o2(total, penyetuju, pelaku):
    if total <= 10_000_000:
        return "diterima"
    if penyetuju and penyetuju != pelaku and jab[penyetuju] == "manajer":
        return "diterima"
    return "ditolak"


for lab, args in [("(a)", (8_000_000, None, "X")), ("(b)", (12_000_000, None, "X")),
                  ("(c)", (12_000_000, "Budi", "X")), ("(d)", (12_000_000, "Sari", "X")),
                  ("(e)", (12_000_000, "Sari", "Sari"))]:
    out("O2", lab, o2(*args))

# O3
izin = {("draf", "diajukan"), ("diajukan", "disetujui"), ("diajukan", "ditolak"), ("disetujui", "diposting")}
for lab, a, b in [("(a)", "draf", "diajukan"), ("(b)", "draf", "diposting"), ("(c)", "diposting", "draf")]:
    out("O3", lab, "diterima" if a == b or (a, b) in izin else "ditolak")

# R1
batch = [[100, d(15, 1), d(15, 1, 2027)], [50, d(10, 3), d(10, 3, 2027)]]
pakai, ambil = 120, []
for bt in batch:
    if bt[2] <= d(5, 6):
        continue
    x = min(pakai, bt[0])
    bt[0] -= x
    pakai -= x
    ambil.append((str(bt[1]), x))
out("R1", "(a) asal 120 poin", ambil)
for lab, T in [("(b) saldo per 1 Feb 2027", d(1, 2, 2027)), ("(c) saldo per 1 Apr 2027", d(1, 4, 2027))]:
    out("R1", lab, sum(q for q, dapat, exp in batch if dapat <= T < exp))

# X1
vol = F(40 * 30 * 20, 5000)
brt = max(F(23, 10), vol)
tagih = F(math.ceil(brt / F(1, 2))) * F(1, 2)
out("X1", "ongkos kirim", rp(tagih * 9000), f"vol {vol} kg, aktual 2,3, ditagih {tagih} kg")
