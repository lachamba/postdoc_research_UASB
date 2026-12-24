# -*- coding: utf-8 -*-
"""
E3.6 — Análisis de validez de contenido y de concordancia entre jueces.

Implementa las decisiones metodológicas D06 y D07 del proyecto:

  D06  Índice de validez de contenido según Polit y Beck: I-CVI por ítem, S-CVI/Ave y
       S-CVI/UA por escala, con dicotomización de la escala Likert 1-5 (valores 4 y 5 =
       pertinente; 1, 2 y 3 = no pertinente), más kappa modificado con corrección por
       acuerdo esperado por azar.
  D07  W de Kendall global sobre el ordenamiento de los ítems, con prueba de permutación
       (Monte Carlo) en lugar de la aproximación chi-cuadrado, que no es fiable con cinco
       jueces. Se reportan W, el valor p de permutación, el número de permutaciones y la
       semilla.

Referencias metodológicas verificadas en CrossRef:
  Lynn, M. R. (1986). Determination and quantification of content validity.
    Nursing Research, 35(6), 382-386. https://doi.org/10.1097/00006199-198611000-00017
  Polit, D. F., & Beck, C. T. (2006). The content validity index: are you sure you know
    what's being reported? Critique and recommendations. Research in Nursing & Health,
    29(5), 489-497. https://doi.org/10.1002/nur.20147
  Polit, D. F., Beck, C. T., & Owen, S. V. (2007). Is the CVI an acceptable indicator of
    content validity? Appraisal and recommendations. Research in Nursing & Health, 30(4),
    459-467. https://doi.org/10.1002/nur.20199
    Del resumen de autor de este último: los ítems con un I-CVI de 0,78 o superior, con
    tres o más expertos, pueden considerarse evidencia de buena validez de contenido. El
    umbral de 0,80 que fija el Plan es por tanto más exigente que ese criterio.

Uso:
    python analisis_validez_concordancia_E3.6.py respuestas.csv
    python analisis_validez_concordancia_E3.6.py --demo     # datos SIMULADOS, no resultados

Entrada: CSV con el formato de plantilla_respuestas_E3.3.csv (una fila por experto,
una columna por ítem, con los códigos P1..P4, C1..C4, S1..S4, I1..I4).
"""
import sys, math, json
import numpy as np
import pandas as pd

UMBRAL_ICVI = 0.80          # Plan, Tabla 1
UMBRAL_W    = 0.70          # decisión D07
ALFA        = 0.05          # decisión D07
N_PERM      = 100_000       # decisión D07
SEMILLA     = 20260927      # decisión D07
PERTINENTES = (4, 5)        # decisión D06

ITEMS = ["P1","P2","P3","P4","C1","C2","C3","C4","S1","S2","S3","S4","I1","I2","I3","I4"]
DIM = {"P":"Pertinencia","C":"Coherencia interna","S":"Suficiencia regulatoria",
       "I":"Implementabilidad institucional"}


def cargar(path):
    df = pd.read_csv(path)
    col = [c for c in df.columns if c in ITEMS]
    if len(col) != len(ITEMS):
        raise ValueError(f"faltan columnas de ítems: {sorted(set(ITEMS)-set(col))}")
    X = df[ITEMS].apply(pd.to_numeric, errors="coerce")
    X = X.dropna(how="all")
    if X.isna().any().any():
        faltan = [(df.iloc[i].get("Correlativo de respuesta", i), c)
                  for i, c in zip(*np.where(X.isna()))]
        raise ValueError(f"respuestas incompletas, no se imputan: {faltan}")
    fuera = sorted(set(np.unique(X.values)) - {1,2,3,4,5})
    if fuera:
        raise ValueError(f"valores fuera de la escala 1-5: {fuera}")
    idx = df.loc[X.index, "Correlativo de respuesta"] if "Correlativo de respuesta" in df else X.index
    X.index = list(idx)
    return X


def p_azar(n, a):
    """Probabilidad de acuerdo por azar de Polit, Beck y Owen (2007)."""
    return math.comb(n, a) * 0.5 ** n


def kappa_modificado(icvi, n):
    a = round(icvi * n)
    pc = p_azar(n, a)
    return (icvi - pc) / (1 - pc), pc


def interpreta_kappa(k):
    # Bandas ampliamente reproducidas en la literatura de validez de contenido.
    # PENDIENTE DE VERIFICACIÓN: la tabla primaria de Polit, Beck y Owen (2007) no ha
    # podido obtenerse (artículo cerrado); estas bandas deben confirmarse antes de
    # publicarse como atribución literal.
    if k >= 0.75: return "excelente"
    if k >= 0.60: return "bueno"
    if k >= 0.40: return "aceptable"
    return "insuficiente"


def ivc(X):
    n = len(X)
    filas = []
    for c in ITEMS:
        a = int(X[c].isin(PERTINENTES).sum())
        icvi = a / n
        k, pc = kappa_modificado(icvi, n)
        filas.append({"Ítem": c, "Dimensión": DIM[c[0]], "Jueces": n,
                      "Jueces que lo consideran pertinente": a,
                      "I-CVI": round(icvi, 4),
                      "Acuerdo esperado por azar": round(pc, 5),
                      "Kappa modificado": round(k, 4),
                      "Interpretación del kappa": interpreta_kappa(k),
                      "Alcanza el umbral de 0,80": "Sí" if icvi >= UMBRAL_ICVI else "No",
                      "Media": round(X[c].mean(), 3), "Mediana": float(X[c].median()),
                      "Desviación típica": round(X[c].std(ddof=1), 3),
                      "Mínimo": int(X[c].min()), "Máximo": int(X[c].max())})
    df = pd.DataFrame(filas)
    escala = {
        "S-CVI/Ave (promedio de los I-CVI)": round(df["I-CVI"].mean(), 4),
        "S-CVI/UA (proporción de ítems con acuerdo unánime)":
            round(float((df["I-CVI"] == 1.0).mean()), 4),
        "Ítems por debajo del umbral": int((df["I-CVI"] < UMBRAL_ICVI).sum()),
        "Ítems problemáticos": ", ".join(df.loc[df["I-CVI"] < UMBRAL_ICVI, "Ítem"]) or "ninguno",
    }
    por_dim = (df.groupby("Dimensión")
                 .agg(**{"I-CVI medio": ("I-CVI","mean"), "Ítems": ("Ítem","count"),
                         "Ítems bajo umbral": ("Alcanza el umbral de 0,80",
                                               lambda s: int((s=="No").sum())),
                         "Media de puntuación": ("Media","mean")})
                 .round(4).reset_index())
    return df, escala, por_dim


def w_kendall(X):
    """W de Kendall con corrección por empates. Jueces en filas, ítems en columnas."""
    R = X.rank(axis=1, method="average").values
    m, k = R.shape                       # m jueces, k ítems
    S = ((R.sum(axis=0) - R.sum() / k) ** 2).sum()
    T = 0.0
    for i in range(m):
        _, cnt = np.unique(R[i], return_counts=True)
        T += ((cnt ** 3 - cnt).sum())
    den = (m ** 2 * (k ** 3 - k) - m * T) / 12.0
    return (S / den if den > 0 else float("nan")), R


def permutacion(X, n_perm=N_PERM, semilla=SEMILLA):
    W, R = w_kendall(X)
    rng = np.random.default_rng(semilla)
    m, k = R.shape
    nulo = np.empty(n_perm)
    for b in range(n_perm):
        P = np.array([rng.permutation(R[i]) for i in range(m)])
        S = ((P.sum(axis=0) - P.sum() / k) ** 2).sum()
        T = sum(((np.unique(P[i], return_counts=True)[1] ** 3
                  - np.unique(P[i], return_counts=True)[1]).sum()) for i in range(m))
        den = (m ** 2 * (k ** 3 - k) - m * T) / 12.0
        nulo[b] = S / den if den > 0 else np.nan
    p = (1 + np.nansum(nulo >= W)) / (1 + n_perm)   # estimador sesgado a la seguridad
    return {"W de Kendall": round(float(W), 4), "Jueces": m, "Ítems": k,
            "Valor p de permutación": float(p), "Permutaciones": n_perm,
            "Semilla": semilla, "Umbral adoptado (D07)": UMBRAL_W, "Alfa": ALFA,
            "Alcanza el umbral": "Sí" if W >= UMBRAL_W else "No",
            "Concordancia significativa": "Sí" if p < ALFA else "No",
            "Unidad de la concordancia": "ordenamiento de los 16 ítems, no nivel absoluto"}


def demo():
    """Genera respuestas SIMULADAS. No son datos reales ni resultados de validación."""
    rng = np.random.default_rng(SEMILLA)
    base = {"P1":5,"P2":4,"P3":5,"P4":4,"C1":4,"C2":4,"C3":5,"C4":3,
            "S1":5,"S2":3,"S3":4,"S4":4,"I1":4,"I2":3,"I3":2,"I4":3}
    filas = []
    for j in range(5):
        f = {"Correlativo de respuesta": f"E{j+1}", "Fecha de respuesta": "SIMULADO"}
        for c, b in base.items():
            f[c] = int(np.clip(b + rng.integers(-1, 2), 1, 5))
        filas.append(f)
    return pd.DataFrame(filas)


def main():
    demo_mode = "--demo" in sys.argv
    if demo_mode:
        X = demo().set_index("Correlativo de respuesta")[ITEMS]
        etiqueta = "DATOS SIMULADOS — NO SON RESULTADOS DE VALIDACIÓN"
    else:
        ruta = [a for a in sys.argv[1:] if not a.startswith("--")]
        if not ruta:
            print(__doc__); sys.exit(1)
        X = cargar(ruta[0])
        etiqueta = f"Datos reales de {len(X)} expertos: {', '.join(map(str, X.index))}"
    if len(X) < 5:
        print(f"ADVERTENCIA: {len(X)} jueces. El Plan exige n >= 5; el análisis no debe "
              f"reportarse como validación.")

    ic, escala, por_dim = ivc(X)
    pref = "SIMULADO_" if demo_mode else ""
    ic.to_csv(f"{pref}ivc_por_item_E3.6.csv", index=False)
    por_dim.to_csv(f"{pref}ivc_por_dimension_E3.6.csv", index=False)
    conc = permutacion(X, n_perm=1000 if demo_mode else N_PERM)
    pd.DataFrame([{**escala, **conc, "Procedencia de los datos": etiqueta}]).T.to_csv(
        f"{pref}resumen_validez_E3.6.csv", header=["Valor"])

    print("=" * 74); print(etiqueta); print("=" * 74)
    print(ic[["Ítem","Dimensión","I-CVI","Kappa modificado","Interpretación del kappa",
              "Alcanza el umbral de 0,80","Media"]].to_string(index=False))
    print("\n-- Escala --")
    for k, v in escala.items(): print(f"  {k}: {v}")
    print("\n-- Concordancia --")
    for k, v in conc.items(): print(f"  {k}: {v}")
    print("\n-- Por dimensión --"); print(por_dim.to_string(index=False))
    if demo_mode:
        print("\n" + "!" * 74)
        print("Los valores anteriores provienen de datos simulados con semilla fija y")
        print("sirven únicamente para verificar que el procedimiento de cálculo corre.")
        print("No constituyen evidencia de validación del modelo.")
        print("!" * 74)


if __name__ == "__main__":
    main()
