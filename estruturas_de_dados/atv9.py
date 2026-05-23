notas = [7, 8, 6, 9, 5, 10, 7, 6, 8, 9, 4, 7, 8, 6, 9, 10, 5, 7, 8, 6]

print("=== RELATÓRIO ===")
print()

media = sum(notas)/len(notas)
print("Média da turma:", round(media, 2))

ranking = sorted(notas, reverse=True)
print("Ranking:", ranking)

acima = 0
aprovados = 0
abaixo = 0
faixa1 = 0
faixa2 = 0
faixa3 = 0
maior_nota = max(notas)
menor_nota = min(notas)

for nota in notas:
    if nota > media:
        acima += 1
    elif nota < media:
        abaixo += 1

    if nota >= 7:
        aprovados += 1

    if nota <= 5:
        faixa1 += 1
    elif nota <= 7:
        faixa2 += 1
    else: 
        faixa3 += 1

percentual = (aprovados / len(notas))*100
print("Notas acima da média:", acima)
print("Notas abaixo da média:", abaixo)
print("Alunos aprovados:", aprovados)
print("Percentual de alunos aprovados:", percentual)
print("Alunos na faixa 1 (0-5):", faixa1)
print("Alunos na faixa 2 (6-7):", faixa2)
print("Alunos na faixa 1 (8-10):", faixa3)
print("Maior nota:", maior_nota)
print("Menor nota:", menor_nota)



