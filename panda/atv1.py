import pandas as pd

dados = {
    "Nomes": ["Ana", "Arthur", "Mariana"],
    "Notas": [8, 7, 10],
    "Frequencia": [80, 90, 100]
}

df = pd.DataFrame(dados)

print(df)

media = df["Notas"].mean()
print("Média:", round(media, 2))