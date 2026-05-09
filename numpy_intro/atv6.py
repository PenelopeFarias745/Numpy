import numpy as np

notas = np.array([5, 6, 7, 8, 9])

media = np.mean(notas)
acima = notas[notas > media]

print("Média:", media)
print("Valores acima da média:", acima)