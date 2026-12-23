"""A 10. fejezet hétköznapi példáinak számai (kitalált, szemléltető adatok).

1. Laptopválasztás két szempont szerint: dominancia és Pareto-front.
2. Telefonkijelző mérete: két felhasználó nem monoton hasznossági függvénye.
Futtatás: python _shared/esetek/dontes_peldak.py
"""
import numpy as np

# 1. Laptopok: ár (ezer Ft, kisebb a jobb), üzemidő (óra, nagyobb a jobb)
LAPTOP = {"L1": (250, 6), "L2": (300, 9), "L3": (350, 8), "L4": (400, 12),
          "L5": (450, 10), "L6": (500, 15), "L7": (380, 7), "L8": (550, 14)}

def dominal(a, b):
    """a dominálja b-t: ár ≤, üzemidő ≥, és legalább egyben szigorúan jobb."""
    (pa, ua), (pb, ub) = a, b
    return pa <= pb and ua >= ub and (pa < pb or ua > ub)

def pareto(adat):
    return [k for k in adat if not any(dominal(adat[j], adat[k]) for j in adat if j != k)]

# 2. Telefonkijelző: töréspontos (lineárisan interpolált) hasznossági függvények
EGYKEZES = [(4.7, 0.0), (5.0, 0.2), (5.8, 0.9), (6.1, 1.0), (6.4, 0.8), (6.9, 0.2), (7.2, 0.0)]
FILMNEZO = [(5.0, 0.0), (5.8, 0.4), (6.4, 0.8), (6.7, 1.0), (7.0, 0.9), (7.4, 0.5)]
TELEFON = {"T1": 5.8, "T2": 6.3, "T3": 6.8}

def u(fv, x):
    xs, ys = zip(*fv)
    return float(np.interp(x, xs, ys))

if __name__ == "__main__":
    nd = pareto(LAPTOP)
    print("nem dominált laptopok:", nd)
    for k in LAPTOP:
        if k not in nd:
            dom = [j for j in LAPTOP if j != k and dominal(LAPTOP[j], LAPTOP[k])]
            print(f"  {k} {LAPTOP[k]} dominálja: {dom}")
    print("telefonok hasznossága (egykezes / filmnéző):")
    for t, x in TELEFON.items():
        print(f"  {t} {x}\": {u(EGYKEZES, x):.2f} / {u(FILMNEZO, x):.2f}")
