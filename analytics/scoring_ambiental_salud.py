import pandas as pd
import numpy as np
from pathlib import Path

# ===============================
# CONFIGURACIÓN DE RUTAS
# ===============================
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "data" / "bd_scored.csv"
OUTPUT_PATH = BASE_DIR / "data" / "bd_scored_ambiental.csv"

# ===============================
# CARGA DE DATA
# ===============================
df = pd.read_csv(INPUT_PATH)

print("Dataset cargado:", df.shape)

# ===============================
# LIMPIEZA Y NORMALIZACIÓN
# ===============================

# --- Estabilidad física ---
df["estabilidad_fisica"] = (
    df["estabilidad_fisica"]
    .astype(str)
    .str.replace(",", ".", regex=False)
)

df["estabilidad_fisica"] = pd.to_numeric(df["estabilidad_fisica"], errors="coerce").fillna(0)

# --- Generación de polvo ---
df["generacion_polvo"] = pd.to_numeric(df["generacion_polvo"], errors="coerce").fillna(0).astype(int)

# --- Presencia ANP ---
df["presencia_ANP"] = pd.to_numeric(df["presencia_ANP"], errors="coerce").fillna(0).astype(int)

# --- Comunidad indígena ---
df["comunidad_indigena"] = pd.to_numeric(df["comunidad_indigena"], errors="coerce").fillna(0).astype(int)

# --- Conflicto social ---
df["conflicto_social"] = pd.to_numeric(df["conflicto_social"], errors="coerce").fillna(0).astype(int)

# --- Metales ---
for col in ["conc_As_mgL", "conc_Pb_mgL", "conc_Cd_mgL", "conc_Hg_mgL"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# --- Variables numéricas clave ---
num_cols = [
    "dist_agua_potable_km", "poblacion_dependiente_agua", "uso_agricola_agua",
    "hectareas_agricolas_riesgo", "valor_produccion_anual_soles",
    "contenido_MO_pct", "poblacion_5km", "pct_ninos_menores5",
    "pct_embarazadas", "pct_adultos_mayores"
]

for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

print("Limpieza de datos completada.")

# ===============================
# FUNCIONES DE SCORING
# ===============================

# 1. IVA
def score_iva(row):
    d = row["dist_agua_potable_km"]
    p = row["poblacion_dependiente_agua"]
    u = row["uso_agricola_agua"]

    if d > 5: sd = 10
    elif d > 2: sd = 30
    elif d > 1: sd = 50
    elif d > 0.5: sd = 70
    else: sd = 90

    if p < 100: sp = 10
    elif p < 500: sp = 30
    elif p < 2000: sp = 50
    elif p < 5000: sp = 70
    else: sp = 90

    if u == 0: su = 10
    elif u == 1: su = 50
    else: su = 90

    return sd * 0.4 + sp * 0.3 + su * 0.3

# 2. PBCA
def score_pbca(row):
    max_ratio = max(
        row["conc_As_mgL"],
        row["conc_Pb_mgL"],
        row["conc_Cd_mgL"],
        row["conc_Hg_mgL"]
    )

    if max_ratio < 0.1: return 10
    elif max_ratio < 0.5: return 30
    elif max_ratio < 2: return 50
    elif max_ratio < 5: return 70
    else: return 90

# 3. IAA
def score_iaa(row):
    h = row["hectareas_agricolas_riesgo"]

    if h == 0: return 10
    elif h < 10: return 30
    elif h < 50: return 50
    elif h < 200: return 70
    else: return 90

# 4. DSES
def score_dses(row):
    mo = row["contenido_MO_pct"]
    anp = row["presencia_ANP"]

    if anp == 1 and mo > 5: return 90
    elif mo > 4: return 70
    elif mo > 2: return 50
    elif mo > 1: return 30
    else: return 10

# 5. IEP
def score_iep(row):
    p = row["poblacion_5km"]

    if p < 100: return 10
    elif p < 500: return 30
    elif p < 2000: return 50
    elif p < 5000: return 70
    else: return 90

# 6. REA
def score_rea(row):
    max_ratio = max(
        row["conc_As_mgL"],
        row["conc_Pb_mgL"],
        row["conc_Cd_mgL"],
        row["conc_Hg_mgL"]
    )

    if max_ratio < 0.5: return 20
    elif max_ratio < 1: return 40
    elif max_ratio < 2: return 60
    elif max_ratio < 5: return 80
    else: return 95

# 7. IEO
def score_ieo(row):
    polvo = row["generacion_polvo"]
    est = row["estabilidad_fisica"]

    if est > 1.5 and polvo == 0: return 10
    elif polvo == 1: return 40
    elif polvo == 2: return 70
    else: return 90

# 8. SSAT
def score_ssat(row):
    score = 0

    if row["presencia_ANP"] == 1:
        score += 80
    if row["comunidad_indigena"] == 1:
        score += 70
    if row["conflicto_social"] == 1:
        score += 30

    act = str(row["actividad_economica"]).lower()
    if "agric" in act:
        score += 60
    elif "ganad" in act:
        score += 40
    elif "min" in act:
        score += 20

    return min(score, 100)

# ===============================
# APLICACIÓN DE SCORING
# ===============================

df["IVA_score"] = df.apply(score_iva, axis=1)
df["PBCA_score"] = df.apply(score_pbca, axis=1)
df["IAA_score"] = df.apply(score_iaa, axis=1)
df["DSES_score"] = df.apply(score_dses, axis=1)
df["IEP_score"] = df.apply(score_iep, axis=1)
df["REA_score"] = df.apply(score_rea, axis=1)
df["IEO_score"] = df.apply(score_ieo, axis=1)
df["SSAT_score"] = df.apply(score_ssat, axis=1)

# ===============================
# SCORE AMBIENTAL Y SALUD TOTAL
# ===============================

df["Score_Ambiental_Salud"] = (
    df["IVA_score"] * 0.15 +
    df["PBCA_score"] * 0.15 +
    df["IAA_score"] * 0.15 +
    df["DSES_score"] * 0.10 +
    df["IEP_score"] * 0.20 +
    df["REA_score"] * 0.15 +
    df["IEO_score"] * 0.10
)

# ===============================
# GUARDAR RESULTADO
# ===============================

df.to_csv(OUTPUT_PATH, index=False)

print("Scoring ambiental completo generado")