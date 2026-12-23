"""A 21. fejezet ütemezési példája: a KoboCella-projekt hálóterve kilenc,
összevont tevékenységgel. A részletes, 18 tevékenységes terv a Gyakorlati
útmutató WBS-eszközlapjáé (gyakorlat/sablonok/_wbs_adat.py); itt annak
összevonását számoljuk: a kritikus út és a PERT-becslés megegyezik vele.
Időegység: hét. Futtatás: python _shared/esetek/utemezes_kobo.py
"""
import sys
from math import erf, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "gyakorlat" / "sablonok"))
from _wbs_adat import TEV as RESZLETES  # noqa: E402

R = {t[0]: t for t in RESZLETES}  # id -> (id, név, wbs, o, m, p, előzők)

# összevont tevékenység: (megnevezés, sorban egymást követő részletes elemek, előzmények)
TEV = {
    "A": ("követelmények és alapvonal", ["A1"], []),
    "B": ("részletes terv és felülvizsgálat", ["A2"], ["A"]),
    "C": ("kobot és befogó beszerzése", ["A4"], ["B"]),
    "D": ("vezérlés és biztonsági rendszer", ["A3"], ["B"]),
    "E": ("kezelőfelület és MES-kapcsolat", ["A6"], ["B"]),
    "F": ("csavarozó egység és cellakeret", ["A5"], ["B"]),
    "G": ("integráció és gyári átvétel", ["A9", "A10"], ["C", "D", "E", "F"]),
    "H": ("szállítás, telepítés, képzés", ["A12", "A14"], ["G"]),
    "I": ("validáció és átadás", ["A15", "A16"], ["H"]),
}

def hossz(k):
    return sum(R[r][4] for r in TEV[k][1])

def pert(k):
    te = sum((R[r][3] + 4 * R[r][4] + R[r][5]) / 6 for r in TEV[k][1])
    var = sum(((R[r][5] - R[r][3]) / 6) ** 2 for r in TEV[k][1])
    return te, var

def cpm():
    rend = list(TEV)
    ES, EF = {}, {}
    for k in rend:
        ES[k] = max((EF[p] for p in TEV[k][2]), default=0)
        EF[k] = ES[k] + hossz(k)
    T = max(EF.values())
    LS, LF = {}, {}
    for k in reversed(rend):
        utod = [j for j in rend if k in TEV[j][2]]
        LF[k] = min((LS[j] for j in utod), default=T)
        LS[k] = LF[k] - hossz(k)
    tart = {k: LS[k] - ES[k] for k in rend}
    return T, ES, EF, LS, LF, tart

def phi(z):
    return 0.5 * (1 + erf(z / sqrt(2)))

if __name__ == "__main__":
    T, ES, EF, LS, LF, tart = cpm()
    print(f"projekt időtartama: {T} hét")
    for k in TEV:
        print(f"  {k} {TEV[k][0]:<36} d={hossz(k):>2}  ES={ES[k]:>2} EF={EF[k]:>2} LS={LS[k]:>2} LF={LF[k]:>2} tartalék={tart[k]}")
    krit = [k for k in TEV if tart[k] == 0]
    print("kritikus út:", "–".join(krit))
    te_sum = var_sum = 0.0
    for k in krit:
        te, var = pert(k); te_sum += te; var_sum += var
        print(f"  PERT {k}: te={te:.2f}  sigma={sqrt(var):.2f}")
    print("  C három értéke:", R["A4"][3:6])
    sig = sqrt(var_sum)
    print(f"PERT: várható {te_sum:.2f} hét, szórás {sig:.2f} hét")
    for hatar in (31, 33, 35):
        print(f"  P(T <= {hatar}) = {phi((hatar - te_sum) / sig):.3f}")
