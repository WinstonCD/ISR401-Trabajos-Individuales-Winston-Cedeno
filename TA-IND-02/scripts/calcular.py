#!/usr/bin/env python3
"""Calculo de Kano, votacion ponderada y correlacion de Spearman (TA-IND-02).

Entradas (desde la carpeta TA-IND-02):
  requisitos.csv        id,tipo,requisito,moscow,esfuerzo,justificacion
  datos/kano.csv        exportacion del formulario Kano (columnas C1-F, C1-D, ... C8-D)
  datos/votacion.csv    exportacion del formulario de votacion (columnas RF-01 ... RC-08)
Salidas:
  datos/resultados_kano.csv, datos/resultados_votacion.csv, datos/resultados_spearman.csv
Solo usa la biblioteca estandar.
"""
import csv
import math
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MOSCOW_VALOR = {"Must": 4, "Should": 3, "Could": 2, "Won't": 1}
ORDEN = ["L", "B", "N", "T", "D"]  # Me gusta, Basico, Me da igual, Lo tolero, No me gusta
TABLA_KANO = {
    "L": ["Q", "A", "A", "A", "O"],
    "B": ["R", "I", "I", "I", "M"],
    "N": ["R", "I", "I", "I", "M"],
    "T": ["R", "I", "I", "I", "M"],
    "D": ["R", "R", "R", "R", "Q"],
}
PRIORIDAD_EMPATE = ["M", "O", "A", "I"]  # criterio de desempate (Berger et al.)


def leer_csv(ruta):
    with open(ruta, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def codigo_respuesta(texto):
    t = texto.strip().lower()
    if t.startswith("no me gusta"):
        return "D"
    if t.startswith("me gusta"):
        return "L"
    if t.startswith("es b"):
        return "B"
    if t.startswith("me da igual"):
        return "N"
    if t.startswith("lo tolero"):
        return "T"
    raise ValueError(f"Respuesta Kano no reconocida: {texto!r}")


def clasificar(f, d):
    return TABLA_KANO[f][ORDEN.index(d)]


def rangos_promedio(valores, descendente=True):
    """Rango 1 = mayor prioridad. Empates reciben el rango promedio."""
    idx = sorted(range(len(valores)), key=lambda i: valores[i], reverse=descendente)
    rangos = [0.0] * len(valores)
    i = 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and valores[idx[j + 1]] == valores[idx[i]]:
            j += 1
        prom = (i + j) / 2 + 1
        for k in range(i, j + 1):
            rangos[idx[k]] = prom
        i = j + 1
    return rangos


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den if den else float("nan")


def kano():
    filas = leer_csv(RAIZ / "datos" / "kano.csv")
    cols = filas[0].keys()
    caracteristicas = sorted({m.group(1) for c in cols if (m := re.match(r"^(C\d+)-[FD]\b", c))},
                             key=lambda s: int(s[1:]))
    salida = []
    for c in caracteristicas:
        colF = next(k for k in cols if re.match(rf"^{c}-F\b", k))
        colD = next(k for k in cols if re.match(rf"^{c}-D\b", k))
        cuenta = Counter(clasificar(codigo_respuesta(r[colF]), codigo_respuesta(r[colD])) for r in filas)
        mayor = max(cuenta[k] for k in "AOMIRQ")
        ganadoras = [k for k in "AOMIRQ" if cuenta[k] == mayor]
        if len(ganadoras) == 1:
            categoria = ganadoras[0]
        else:
            categoria = next((k for k in PRIORIDAD_EMPATE if k in ganadoras), ganadoras[0])
            categoria += " (empate: " + "/".join(ganadoras) + ")"
        base = cuenta["A"] + cuenta["O"] + cuenta["M"] + cuenta["I"]
        mejor = (cuenta["A"] + cuenta["O"]) / base if base else float("nan")
        peor = -(cuenta["O"] + cuenta["M"]) / base if base else float("nan")
        salida.append({"caracteristica": c, "n": len(filas), **{k: cuenta[k] for k in "AOMIRQ"},
                       "categoria": categoria, "mejor": round(mejor, 3), "peor": round(peor, 3)})
    campos = ["caracteristica", "n", "A", "O", "M", "I", "R", "Q", "categoria", "mejor", "peor"]
    with open(RAIZ / "datos" / "resultados_kano.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(salida)
    print(f"Kano: {len(filas)} participantes, {len(salida)} caracteristicas")
    for s in salida:
        print("  ", s["caracteristica"], s["categoria"], {k: s[k] for k in "AOMIRQ"})
    if len(filas) < 5 or len(salida) != 8:
        print("AVISO: la guia exige al menos 5 participantes y 8 caracteristicas.")


def votacion(reqs):
    filas = leer_csv(RAIZ / "datos" / "votacion.csv")
    ids = [r["id"] for r in reqs]
    col = {}
    for k in filas[0].keys():
        m = re.match(r"^(R[FC]-\d{2})\b", k)
        if m:
            col[m.group(1)] = k
    faltan = [i for i in ids if i not in col]
    if faltan:
        sys.exit(f"Faltan columnas de votacion para: {faltan}")
    total = {i: 0 for i in ids}
    for n, fila in enumerate(filas, 1):
        pts = {i: int(fila[col[i]]) for i in ids}
        if sum(pts.values()) != 100:
            sys.exit(f"Participante {n}: suma {sum(pts.values())}, deben ser 100 puntos.")
        for i in ids:
            total[i] += pts[i]
    rango = rangos_promedio([total[i] for i in ids])
    with open(RAIZ / "datos" / "resultados_votacion.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "puntos_totales", "promedio", "rango_votacion"])
        for i, r in zip(ids, rango):
            w.writerow([i, total[i], round(total[i] / len(filas), 2), r])
    print(f"Votacion: {len(filas)} participantes (minimo exigido: 3)")
    return [total[i] for i in ids], rango


def main():
    reqs = leer_csv(RAIZ / "requisitos.csv")
    # Regla de la guia: Must no mayor al 60 % del esfuerzo
    esf = {k: 0 for k in MOSCOW_VALOR}
    for r in reqs:
        esf[r["moscow"]] += int(r["esfuerzo"])
    tot = sum(esf.values())
    print("Esfuerzo:", esf, f"Must = {100 * esf['Must'] / tot:.1f} %")
    kano()
    _, rango_v = votacion(reqs)
    rango_m = rangos_promedio([MOSCOW_VALOR[r["moscow"]] for r in reqs])
    rho = pearson(rango_m, rango_v)
    with open(RAIZ / "datos" / "resultados_spearman.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "moscow", "rango_moscow", "rango_votacion"])
        for r, a, b in zip(reqs, rango_m, rango_v):
            w.writerow([r["id"], r["moscow"], a, b])
        w.writerow([])
        w.writerow(["spearman_rho", round(rho, 4)])
    print(f"Spearman MoSCoW vs votacion (rangos promedio): rho = {rho:.4f}")


if __name__ == "__main__":
    main()
