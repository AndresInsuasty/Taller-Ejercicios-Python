import pandas as pd

df = pd.read_csv("data/personas.csv")

cantidad = df["email"].astype(str).str.strip().str.lower().str.endswith("@gmail.com").sum()

print(f"Existen {cantidad} registros cuyo correo electrónico pertenece al dominio 'gmail.com'.")