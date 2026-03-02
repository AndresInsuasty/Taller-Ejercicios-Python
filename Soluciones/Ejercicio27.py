import pandas as pd

df = pd.read_csv("data/personas.csv")

df["ciudad"] = df["ciudad"].astype(str).str.strip().str.lower()
df["profesion"] = df["profesion"].astype(str).str.strip().str.lower()

resultado = (
    df[df["profesion"] == "ingeniero"]
    .groupby("ciudad")
    .size()
    .sort_values(ascending=False)
    .head(1)
)

ciudad = resultado.index[0]
cantidad = resultado.iloc[0]

print(f" La ciudad con mayor cantidad de Ingenieros es '{ciudad.title()}', con {cantidad} registros.")