import pandas as pd

df = pd.read_csv("data/personas.csv")

df["profesion"] = df["profesion"].astype(str).str.strip().str.lower()
salario = pd.to_numeric(df["salario"], errors="coerce")

cantidad = ((df["profesion"] == "abogado") & (salario > 10_000_000)).sum()

print(f"Hay {cantidad} registros cuya profesión es 'Abogado' y poseen un salario superior a 10,000,000.")