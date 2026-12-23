#!/usr/bin/env python3
"""A megbízhatósági alapkapcsolások szövegbeli számpéldái (kézikönyv, 12.3. szakasz).

Futtatás: python3 _shared/esetek/megbizhatosag.py
A szöveg minden itt kiszámolt számot ebből a kimenetből vesz át.
"""
from math import comb


def soros(*r):
    p = 1.0
    for x in r:
        p *= x
    return p


def parhuzamos(*r):
    q = 1.0
    for x in r:
        q *= (1 - x)
    return 1 - q


def k_n(k, n, r):
    return sum(comb(n, j) * r**j * (1 - r)**(n - j) for j in range(k, n + 1))


print("Soros, R = 0,99 elemenként:")
for n in (1, 5, 20, 50, 100):
    print(f"  n = {n:3d}: R = {0.99**n:.4f}")
print("Párhuzamos, R = 0,90 elemenként:")
for n in (1, 2, 3, 4):
    print(f"  n = {n}: R = {1 - 0.1**n:.4f}")
print("k-ból-n, R = 0,90:")
for k, n in ((1, 2), (2, 2), (1, 3), (2, 3), (3, 3)):
    print(f"  {k}oo{n}: R = {k_n(k, n, 0.90):.4f}")
print("VárosiBringa-állomás, dokkoló A = 0,98:")
print(f"  8 a 10-ből: {k_n(8, 10, 0.98):.4f};  10 a 10-ből: {k_n(10, 10, 0.98):.4f}")
# vegyes példa: otthoni munkavégzés egy munkanapra
laptop, router, vezetekes, mobil, aram = 0.98, 0.99, 0.97, 0.95, 0.999
net = parhuzamos(vezetekes, mobil)
print("Vegyes példa (otthoni munka):")
print(f"  két internetkapcsolat párhuzamosan: {net:.4f}")
print(f"  laptop · router · internet · áram: {soros(laptop, router, net, aram):.4f}")
print(f"  csak vezetékes internettel: {soros(laptop, router, vezetekes, aram):.4f}")
# közös okú hiba béta-tényezővel: a redundáns pár hibájának egy része közös
beta, r = 0.1, 0.90
q = 1 - r
fuggetlen = 1 - ((1 - beta) * q)**2
kozos = (1 - beta * q)
print("Közös okú hiba (béta = 0,1), két R = 0,90 elem:")
print(f"  független feltevéssel: {1 - q**2:.4f}; béta-modellel: {fuggetlen * kozos:.4f}")
