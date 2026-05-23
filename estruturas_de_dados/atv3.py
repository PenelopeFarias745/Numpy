alunos = []

for i in range(5):
    nome = input("Digite o nome do aluno: ")
    nome_padronizado = nome.lower().strip()
    nota = float(input("Insira a nota do aluno: "))
    aluno = {
        "nome": nome,
        "nota": nota
    }
    alunos.append(aluno)
    print()

soma_notas = 0
maior_nota = 0
menor_nota = 10
aprovados = 0
nomes = []

for aluno in alunos:
    nota = aluno["nota"]
    soma_notas += nota

    nomes.append(aluno["nome"])

    if nota >= maior_nota:
        maior_nota = nota

    if nota <= menor_nota:
        menor_nota = nota

    if nota >= 7:
        aprovados += 1

media = soma_notas / len(alunos)
nomes_unicos = set(nomes)

print("=== RELATÓRIO ===")
print("Alunos cadastrados: ")
for aluno in alunos:
    print(aluno)
print("Média da turma: ", round(media, 2))
print("Maior nota: ", maior_nota)
print("Menor nota: ", menor_nota)
print("Alunos aprovados: ", aprovados)
print("Nomes únicos: ", nomes_unicos)
print("Quantidade de alunos diferentes: ", len(nomes_unicos))






