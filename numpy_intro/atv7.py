import numpy as np

notas = np.array([4, 7, 6, 8, 5, 9 , 7])

aprovados = np.sum(notas >= 7)
total = len(notas)

percentual = (aprovados / total)*100

print("Quantidade de aprovados:", aprovados)
print("Percentual de aprovados:", round(percentual, 2), "%")