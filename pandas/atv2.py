import pandas as pd

dados = {
    "Jogador": ["Alex", "Bia", "Carlos", "Duda", "Leo"],
    "Pontos": [1500, 2200, 1800, 900, 2500],
    "Vitorias": [10, 18, 12, 5, 20],
    "Horas_jogadas": [40, 65, 50, 20, 80]
}

df = pd.DataFrame(dados)
print(df)

# Estatísticas do campeonato
media_pontos = round(df["Pontos"].mean(), 2)
maior_pontuacao = df["Pontos"].max()
menor_pontuacao = df["Pontos"].min()

# Jogadores destaque
jogadores_destaque = df[df["Pontos"] >= 1700]

# Ranking
#sort_values: ordenar dados de um df
ranking = df.sort_values(
    by="Pontos", # Coluna
    ascending=False # Direção da ordenação (True: maior -> menor / False: menor -> maior)
)

# Separação por nível
df["Nivel"] = df["Pontos"].apply(
    lambda ponto:
    "Pro-player" if ponto >= 2000 else "Avançado" if ponto >= 1500 else "Iniciante"
)

print("\n=== ESTATÍSTICAS ===")
print("\nMédia dos pontos:", media_pontos)
print("\nMaior pontuação:", maior_pontuacao)
print("\nMenor pontuação:", menor_pontuacao)
print("\nJogadores destaque:\n", jogadores_destaque)
print("\nTabela atualizada:\n", df)
