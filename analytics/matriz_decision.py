import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Paths
BASE_DIR = Path(__file__).resolve().parent.parent

path_risk = BASE_DIR / "data" / "bd_scored_risk.csv"
path_amb  = BASE_DIR / "data" / "bd_scored_ambiental.csv"

# 2. Cargar data
df_risk = pd.read_csv(path_risk)
df_amb  = pd.read_csv(path_amb)

# 3. Seleccionar columnas clave
df_risk = df_risk[[
    "pasivo_id",
    "Nombre del caso",
    "Región",
    "Provincia",
    "Distrito",
    "tipo_pasivo",
    "score_riesgo_tecnico",
    "nivel_riesgo_tecnico"
]]

df_amb = df_amb[[
    "pasivo_id",
    "Score_Ambiental_Salud"
]]

# 4. Merge
df = df_risk.merge(df_amb, on="pasivo_id", how="inner")

# 5. Normalizar a 0-100 (por seguridad)
def norm_0_100(s):
    return 100 * (s - s.min()) / (s.max() - s.min())

df["Score_Tecnico_N"]   = norm_0_100(df["score_riesgo_tecnico"])
df["Score_Ambiental_N"] = norm_0_100(df["Score_Ambiental_Salud"])

# 6. Umbrales estratégicos
UMBRAL_TECNICO = 60
UMBRAL_AMBIENTAL = 60

# 7. Clasificador estratégico
def clasificar(row):
    t = row["Score_Tecnico_N"]
    a = row["Score_Ambiental_N"]

    if a >= UMBRAL_AMBIENTAL and t >= UMBRAL_TECNICO:
        return "🔥 Intervención inmediata"

    elif a >= UMBRAL_AMBIENTAL and t < UMBRAL_TECNICO:
        return "⚠️ Alto impacto - requiere estudio técnico"

    elif a < UMBRAL_AMBIENTAL and t >= UMBRAL_TECNICO:
        return "🛠️ Intervención preventiva"

    else:
        return "👀 Monitoreo y control"

df["Categoria_Intervencion"] = df.apply(clasificar, axis=1)

# 8. Score estratégico combinado (ranking global)
df["Score_Prioridad_Global"] = (
    0.5 * df["Score_Tecnico_N"] +
    0.5 * df["Score_Ambiental_N"]
)

# 9. Ranking final
df = df.sort_values("Score_Prioridad_Global", ascending=False)

# 10. Visualización matriz
plt.figure(figsize=(10,8))

plt.scatter(
    df["Score_Tecnico_N"],
    df["Score_Ambiental_N"],
    s=120,
    alpha=0.7
)

for _, r in df.iterrows():
    label = f'{r["Nombre del caso"]}'
    plt.text(
        r["Score_Tecnico_N"] + 0.5,
        r["Score_Ambiental_N"] + 0.5,
        label,
        fontsize=8
    )
plt.axvline(UMBRAL_TECNICO)
plt.axhline(UMBRAL_AMBIENTAL)

plt.xlabel("Riesgo Técnico (normalizado)")
plt.ylabel("Riesgo Ambiental y Salud (normalizado)")
plt.title("Matriz de Decisión Estratégica de Intervención")

plt.grid(True)
plt.show()

# ========================
# 11. Tabla final ejecutiva
# ========================
df_final = df[[
    "pasivo_id",
    "Nombre del caso",
    "Región",
    "tipo_pasivo",
    "score_riesgo_tecnico",
    "Score_Ambiental_Salud",
    "Score_Prioridad_Global",
    "Categoria_Intervencion"
]]

# 12. Guardar resultado
output_path = BASE_DIR / "data" / "bd_matriz_decision_final.csv"
df_final.to_csv(output_path, index=False)

print(" MATRIZ DE DECISION GENERADA EXITOSAMENTE ")
print(df_final)
