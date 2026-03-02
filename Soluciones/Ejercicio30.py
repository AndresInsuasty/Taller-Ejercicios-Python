import pandas as pd
import codecs

df = pd.read_csv("data/personas.csv")

df["nombre"] = df["nombre_cifrado"].apply(
    lambda x: codecs.decode(str(x), "rot_13")
).str.strip().str.lower()

df["apellido"] = df["apellido_cifrado"].apply(
    lambda x: codecs.decode(str(x), "rot_13")
).str.strip().str.lower()

cantidad = ((df["nombre"] == "jose") & (df["apellido"] == "garcia")).sum()

print(f"Se encontraron {cantidad} registros correspondientes a personas llamadas 'Jose Garcia'.")