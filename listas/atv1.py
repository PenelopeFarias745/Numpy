notas = []

for i in range(5):
    nota = float(input(f"Insira a nota {i+1}: "))
    notas.append(nota)

media = sum(notas)/len(notas)
maior = max(notas)
menor = min(notas)

aprovados = 0
for nota in notas:
    if nota >= 7:
        aprovados += 1
percentual_aprovados = (aprovados/len(notas))*100

print("\n=== RELATÓRIO ===")
print("Notas digitadas: ", notas)
print("Média da turma", media)
print("Maior nota: ", maior)
print("Menor nota: ", menor)
print("Número de aprovados: ", aprovados)
print("Percentual de aprovação: ", percentual_aprovados, "%")
