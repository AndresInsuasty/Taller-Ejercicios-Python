import pandas as pd

df = pd.read_csv("data/personas.csv")

df["ciudad"] = df["ciudad"].astype(str).str.strip().str.lower()
activo = df["activo"].astype(str).str.strip().str.lower()
fecha = pd.to_datetime(df["fecha_nacimiento"], errors="coerce")

cantidad = (
    (df["ciudad"] == "barranquilla") &
    (activo.isin(["true","1","si"])) &
    (fecha.dt.year > 1980)
).sum()

print(f"Se encontraron {cantidad} personas activas que viven en Barranquilla y nacieron después de 1980.")