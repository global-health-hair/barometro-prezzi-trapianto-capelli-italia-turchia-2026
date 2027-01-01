#!/usr/bin/env python3
"""Rifà tutti i numeri del barometro partendo dai due CSV. Nessuna libreria esterna. Uso: python3 calcola.py → risultati.json"""
import csv, json, random, statistics as st
NOSTRO = 1990
def q(v, p):
    v = sorted(v); k = (len(v) - 1) * p; i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)
def boot(v, n=10000):
    g = random.Random(2027); m = sorted(st.median(g.choices(v, k=len(v))) for _ in range(n))
    return [m[int(n * .025)], m[int(n * .975) - 1]]
def riassunto(v): return dict(n=len(v), mediana=st.median(v), q1=q(v, .25), q3=q(v, .75), min=min(v), max=max(v), ic95=boot(v)) if v else None
def leggi(f): return list(csv.DictReader(open(f, encoding="utf-8")))
def punto(r): return float(r["prezzo_3000"]) if r["prezzo_3000"] else (float(r["minimo"]) + float(r["massimo"])) / 2
out = {}
for paese in ("turchia", "italia"):
    R = leggi(paese + ".csv"); FD = [r for r in R if r["tipo_prezzo"] in "FD"]
    out[paese] = dict(righe=len(R), tipi={k: sum(r["tipo_prezzo"] == k for r in R) for k in "FDR"},
        principale=riassunto([punto(r) for r in FD]), solo_fissi=riassunto([punto(r) for r in FD if r["tipo_prezzo"] == "F"]),
        solo_da=riassunto([punto(r) for r in FD if r["tipo_prezzo"] == "D"]), con_intervalli=riassunto([punto(r) for r in R]), senza_intermediari=riassunto([punto(r) for r in FD if r["tipo_entita"] == "clinica"]),
        innesti_2000=riassunto([float(r["prezzo_2000"]) for r in R if r["prezzo_2000"]]), innesti_4000=riassunto([float(r["prezzo_4000"]) for r in R if r["prezzo_4000"]]))
T = [punto(r) for r in leggi("turchia.csv") if r["tipo_prezzo"] in "FD"]
for paese in ("turchia", "italia"):
    v = [punto(r) for r in leggi(paese + ".csv") if r["tipo_prezzo"] in "FD"]; m = [st.median(v[:i] + v[i + 1:]) for i in range(len(v))]
    out[paese]["togliendone_uno"] = [min(m), max(m)]
out["nostro"] = dict(prezzo=NOSTRO, piu_economici=sum(p < NOSTRO for p in T), uguali=sum(p == NOSTRO for p in T), piu_cari=sum(p > NOSTRO for p in T))
# Stesse cliniche per i tre numeri di innesti: così la differenza non dipende da chi entra e chi esce
for paese in ("turchia", "italia"):
    tre = [r for r in leggi(paese + ".csv") if r["prezzo_2000"] and r["prezzo_3000"] and r["prezzo_4000"]]
    out[paese]["stesse_cliniche"] = dict(n=len(tre), prezzo_uguale=sum(r["prezzo_2000"] == r["prezzo_3000"] == r["prezzo_4000"] for r in tre),
        mediane={k: st.median(float(r["prezzo_" + k]) for r in tre) for k in ("2000", "3000", "4000")})
json.dump(out, open("risultati.json", "w"), ensure_ascii=False, indent=1)
for k, v in out.items():
    print("##", k)
    for a, b in v.items(): print("  ", a, b)
