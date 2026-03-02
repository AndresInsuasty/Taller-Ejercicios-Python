import pandas as pd
import codecs

df = pd.read_csv("data/personas.csv")

df["nombre"] = df["nombre_cifrado"].apply(
    lambda x: codecs.decode(str(x), "rot_13")
).str.strip().str.lower()

df["ciudad"] = df["ciudad"].astype(str).str.strip().str.lower()

cantidad = ((df["nombre"] == "carlos") & (df["ciudad"] == "cali")).sum()

print(f"Se encontraron {cantidad} registros con nombre 'Carlos' que viven en la ciudad de Cali.")