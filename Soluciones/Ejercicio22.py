import pandas as pd

df = pd.read_csv("data/personas.csv")

fecha = pd.to_datetime(df["fecha_nacimiento"], errors="coerce")

fecha_actual = pd.Timestamp("2026-02-26")

edad = (fecha_actual - fecha).dt.days // 365

cantidad = (edad > 50).sum()

print(f"A la fecha 2026-02-26, existen {cantidad} personas con más de 50 años.")