# Netflix Analytics

import pandas as pd

dados = {
    "Titulo": ["Stranger Things",
               "Round 6",
               "Avatar",
               "Wandinha", 
               "One Piece",
               "Minecraft Filme",
               "The Batman"],

    "Categoria": [
        "Série",
        "Série",
        "Filme",
        "Série",
        "Anime",
        "Filme",
        "Filme"
    ],

    "Nota": [9, 8, 8, 10, 9, 6, 9],

    "Horas_Assistidas": [20, 12, 3, 8, 50, 2, 4]
}

df = pd.DataFrame(dados)

print("=== NETFLIX ANALYTICS ===")
print(df)

print("\nMédia das notas:", round(df["Nota"].mean(), 2))
print("Média das horas assistidas:", round(df["Horas_Assistidas"].mean(), 2), "hrs")
print("Maior nota:", df["Nota"].max())
print("Menor nota:", df["Nota"].min())

print("\nConteúdos com nota maior que 9:\n", df[df["Nota"] >= 9])


mais_assistido = df[df["Horas_Assistidas"] == df["Horas_Assistidas"].max()]
print("\nConteúdo com mais horas assistidas:")
print(mais_assistido)

print("\nMédia por categoria:")
print(round(df.groupby("Categoria")["Nota"].mean(), 2)) # groupby() -> agrupa dados


