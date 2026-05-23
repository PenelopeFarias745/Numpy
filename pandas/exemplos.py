# Documentação do Pandas: https://pandas.pydata.org/docs/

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


# Selecionar colunas
print(df["Nomes"])
print(df[["Nomes", "Notas"]])

print("Maior", df["Notas"].max())
print("Menor", df["Notas"].min())

print(df.describe())

print("Notas acima de 7:", df[df["Notas"] >= 7])


print("Média da frequência:", df["Frequencia"].mean())
print("Frequência acima de 80:", df[df["Frequencia"] > 80])