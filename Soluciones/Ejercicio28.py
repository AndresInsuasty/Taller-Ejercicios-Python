import pandas as pd

df = pd.read_csv("data/personas.csv")

df["profesion"] = df["profesion"].astype(str).str.strip().str.lower()
df["salario"] = pd.to_numeric(df["salario"], errors="coerce")

resultado = (
    df.groupby("profesion")["salario"]
    .mean()
    .sort_values(ascending=False)
    .head(1)
)

profesion = resultado.index[0]
promedio = resultado.iloc[0]

print(f"La profesión con el salario promedio más alto es '{profesion.title()}', con un promedio de {promedio:.2f}.")