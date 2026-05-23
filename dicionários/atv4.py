alunos = [
    {"nome": "Ana", "nota": 8},
    {"nome": "Carlos", "nota": 6},
    {"nome": "Marina", "nota": 9}
]

soma_notas = 0
maior_nota = 0

print("=== RELATÓRIO ===")

for aluno in alunos:
    print("Aluno:", aluno["nome"])
    print("Nota:", aluno["nota"])
    print()

    soma_notas += aluno["nota"]

    if aluno["nota"] > maior_nota:
        maior_nota = aluno["nota"]

media = soma_notas / len(alunos)

print("Média da turma:", round(media, 2))
print("Maior nota:", maior_nota)

