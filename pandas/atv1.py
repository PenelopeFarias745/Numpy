import pandas as pd

alunos = {
    "Nome": ["Ana", "Lucas", "Maria", "Pedro", "Julia"],
    "Nota": [8, 6, 9, 5, 7]
}

df = pd.DataFrame(alunos)

aprovados = df[df["Nota"] >= 7]

#Criando coluna "situação"
"""df["Situação"] = [
    "Aprovado",
    "Reprovado",
    "Aprovado",
    "Reprovado",
    "Aprovado"
]

print(f"\n{df}")"""

#Criando coluna "situação" - versão automática
"""
df["Situação"] = df["Nota"] >= 7

print(f"\n{df}")
"""

# Melhoria visual

df["Situação"] = df["Nota"].apply(
    lambda nota:
    "Aprovado" if nota >= 7 else "Reprovado"
)

# Estatísticas
print("=== Análise ===")
print(f"\n{df}")
print("\nAlunos aprovados:", aprovados)
print("\nMédia das notas:", round(df["Nota"].mean(), 2))
print("\nMaior nota:", df["Nota"].max())
print("\nMenor nota:", df["Nota"].min())
print("\nOutras estatísticas:", round(df.describe(), 2))