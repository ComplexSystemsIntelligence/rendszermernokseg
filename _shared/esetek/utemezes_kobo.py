"""A 21. fejezet ütemezési példája: a KoboCella-projekt hálótervének
kritikus útja (CPM) és háromértékes becslése (PERT). Időegység: hét.
Futtatás: python _shared/esetek/utemezes_kobo.py
"""
from math import erf, sqrt

# kód: (megnevezés, időtartam, előzmények, (optimista, legvalószínűbb, pesszimista))
TEV = {
    "A": ("követelmények és koncepció", 4, [], (3, 4, 6)),
    "B": ("architektúra és biztonsági koncepció", 3, ["A"], (2, 3, 5)),
    "C": ("robot és csavarozó beszerzése", 10, ["B"], (8, 10, 16)),
    "D": ("biztonsági vezérlés tervezése", 5, ["B"], (4, 5, 7)),
    "E": ("kezelőfelület és munkautasítás", 4, ["B"], (3, 4, 6)),
    "F": ("készülékek tervezése és gyártása", 8, ["B"], (6, 8, 12)),
    "G": ("integráció és beüzemelés", 6, ["C", "D", "F"], (4, 6, 10)),
    "H": ("kezelők képzése", 2, ["E", "G"], (1, 2, 3)),
    "I": ("próbaüzem és átvétel", 4, ["H"], (3, 4, 6)),
}

def cpm(tev):
    rend = list(tev)  # a kódok már topologikus sorrendben vannak
    ES, EF = {}, {}
    for k in rend:
        ES[k] = max((EF[p] for p in tev[k][2]), default=0)
        EF[k] = ES[k] + tev[k][1]
    T = max(EF.values())
    LS, LF = {}, {}
    for k in reversed(rend):
        utod = [j for j in rend if k in tev[j][2]]
        LF[k] = min((LS[j] for j in utod), default=T)
        LS[k] = LF[k] - tev[k][1]
    tart = {k: LS[k] - ES[k] for k in rend}
    return T, ES, EF, LS, LF, tart

def pert(abc):
    a, m, b = abc
    return (a + 4 * m + b) / 6, (b - a) / 6

def phi(z):
    return 0.5 * (1 + erf(z / sqrt(2)))

if __name__ == "__main__":
    T, ES, EF, LS, LF, tart = cpm(TEV)
    print(f"projekt időtartama: {T} hét")
    for k in TEV:
        print(f"  {k} {TEV[k][0]:<38} d={TEV[k][1]:>2}  ES={ES[k]:>2} EF={EF[k]:>2} LS={LS[k]:>2} LF={LF[k]:>2} tartalék={tart[k]}")
    krit = [k for k in TEV if tart[k] == 0]
    print("kritikus út:", "–".join(krit))
    te_sum, var_sum = 0.0, 0.0
    for k in krit:
        te, s = pert(TEV[k][3]); te_sum += te; var_sum += s * s
        print(f"  PERT {k}: te={te:.2f}  sigma={s:.2f}")
    sig = sqrt(var_sum)
    print(f"PERT: várható {te_sum:.2f} hét, szórás {sig:.2f} hét")
    for hatar in (29, 32, 35):
        print(f"  P(T <= {hatar}) = {phi((hatar - te_sum) / sig):.3f}")
