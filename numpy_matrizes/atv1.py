import numpy as np

notas = np.array([
    [7, 8, 6],
    [9, 5, 10],
    [6, 7, 8]
])

print(notas)
print("Linhas:", notas.shape[0])
print("Colunas:", notas.shape[1])

media_alunos = np.mean(notas, axis=1) 
print("Média por aluno:", media_alunos)

media_prova = np.mean(notas, axis=0)
print("Média por prova:", media_prova)

media_geral = np.mean(notas)
print("Média geral:", round(media_geral, 2))

print("Maior nota:", np.max(notas))
print("Menor nota:", np.min(notas))

desvio = np.std(notas)
print("Desvio padrão:", round(desvio, 2))

notas += 1
print(notas)

notas[notas < 7] += 2
print(notas)

aprovados = np.sum(media_alunos >= 7)
print("Aprovados:", aprovados)

melhor = np.max(media_alunos)
print("Melhor média:", melhor)