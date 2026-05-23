import numpy as np

notas = np.array([
    [7, 8, 6],
    [9, 5, 10],
    [6, 7, 8]
])

print(notas[0]) # Acesso a uma linha específica
print(notas[1])

print(notas)
print("Linhas:", notas.shape[0]) # shape --> obtém a quantidade de elementos em uma linha (0)/coluna (1)
print("Colunas:", notas.shape[1])

media_alunos = np.mean(notas, axis=1) # axis --> obtém todos os dados de uma linha (1)
print("Média por aluno:", media_alunos)

media_prova = np.mean(notas, axis=0) # ou coluna (0)
print("Média por prova:", media_prova) # Obs: como esta variável em questão retorna uma estrutura de dado, não é possível usar o método round() 

media_geral = np.mean(notas)
print("Média geral:", round(media_geral, 2))

print("Maior nota:", np.max(notas))
print("Menor nota:", np.min(notas))

desvio = np.std(notas) # std = standard deviation
print("Desvio padrão:", round(desvio, 2))

notas += 1
print(notas)

notas[notas < 7] += 2
print(notas)

aprovados = np.sum(media_alunos >= 7)
print("Aprovados:", aprovados)

melhor = np.max(media_alunos)
print("Melhor média:", melhor)