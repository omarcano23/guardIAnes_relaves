import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # raíz del proyecto

# 1. Cargar data
path = BASE_DIR / "data" / "bd.csv"
df = pd.read_csv(path)

# 2. Funciones de scoring

def score_sulfuros(x):
    if x < 0.3: return 10
    elif x < 1: return 30
    elif x < 3: return 50
    elif x < 5: return 70
    else: return 90

def score_pag(x):
    if x < 10: return 10
    elif x < 30: return 30
    elif x < 60: return 50
    elif x < 100: return 70
    else: return 90

def score_pn(x):
    if x > 120: return 10
    elif x > 80: return 30
    elif x > 40: return 50
    elif x > 20: return 70
    else: return 90

def score_lixiviabilidad(x):
    if x < 1: return 10
    elif x < 2: return 30
    elif x < 5: return 50
    elif x < 10: return 70
    else: return 90

def score_permeabilidad(x):
    if x < 1e-7: return 10
    elif x < 1e-6: return 30
    elif x < 1e-5: return 50
    elif x < 1e-4: return 70
    else: return 90

def score_finos(x):
    if x < 15: return 10
    elif x < 30: return 30
    elif x < 45: return 50
    elif x < 60: return 70
    else: return 90

def score_fs(x):
    if x > 1.6: return 10
    elif x > 1.4: return 30
    elif x > 1.2: return 50
    elif x > 1.1: return 70
    else: return 90

def score_precipitacion(x):
    if x < 300: return 10
    elif x < 600: return 30
    elif x < 900: return 50
    elif x < 1200: return 70
    else: return 90

def score_dist_agua(x):
    if x > 5: return 10
    elif x > 2: return 30
    elif x > 1: return 50
    elif x > 0.5: return 70
    else: return 90

def score_estado(estado):
    e = str(estado).lower()
    if "gestionado" in e or "activo" in e:
        return 20
    elif "cerrado" in e and "ing" in e:
        return 30
    elif "parcial" in e:
        return 60
    elif "abandonado" in e and "sin" not in e:
        return 80
    elif "sin" in e:
        return 95
    else:
        return 50

# 3. Calcular scores técnicos

df["score_sulfuros"] = df["%Sulfuros"].apply(score_sulfuros)
df["score_pag"] = df["PAG"].apply(score_pag)
df["score_pn"] = df["PN"].apply(score_pn)
df["score_lixiviabilidad"] = df["Lixiviabilidad_metales (mg/L)"].apply(score_lixiviabilidad)
df["score_permeabilidad"] = df["Permeabilidad (m/s)"].apply(score_permeabilidad)
df["score_finos"] = df["Granulometría (% finos)"].apply(score_finos)
df["score_fs"] = df["Estabilidad (FS)"].apply(score_fs)
df["score_precipitacion"] = df["Precipitación (mm/año)"].apply(score_precipitacion)
df["score_dist_agua"] = df["Distancia cuerpo de agua (m)"].apply(score_dist_agua)
df["score_estado"] = df["Estado del pasivo"].apply(score_estado)

# 4. Score total ponderado

df["score_riesgo_tecnico"] = (
    df["score_sulfuros"] * 0.15 +
    df["score_pag"] * 0.10 +
    df["score_pn"] * 0.10 +
    df["score_lixiviabilidad"] * 0.05 +
    df["score_permeabilidad"] * 0.10 +
    df["score_finos"] * 0.10 +
    df["score_fs"] * 0.10 +
    df["score_precipitacion"] * 0.10 +
    df["score_dist_agua"] * 0.10 +
    df["score_estado"] * 0.10
)

# 5. Categorizar riesgo

def categorizar(score):
    if score < 20:
        return "Riesgo despreciable"
    elif score < 40:
        return "Riesgo bajo"
    elif score < 60:
        return "Riesgo moderado"
    elif score < 80:
        return "Riesgo alto"
    else:
        return "Riesgo crítico"

df["nivel_riesgo_tecnico"] = df["score_riesgo_tecnico"].apply(categorizar)

# 6. Guardar

output_path = BASE_DIR / "data" / "bd_scored_risk.csv"
df.to_csv(output_path, index=False)

print("Scoring técnico completo generado")