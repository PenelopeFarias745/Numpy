pesos = []

for i in range(5):
    peso = float(input(f"Insira o peso ({i+1} (kg)): "))
    pesos.append(peso)

media = sum(peso) / len(peso)
maior = max(peso)
menor = min(peso)

abaixo = 0
for peso in pesos:
    if peso < 100:
        abaixo += 1
    pesos.append(peso)

percentual = (abaixo / len(pesos)) * 100

print("\n=== RELATÓRIO ===")
print("Pesos registrados:", pesos)
print("Média de pesos:", round(media, 2), "kg")
print("Maior peso:", maior, "kg")
print("Menor peso:", menor, "kg")
print("Peso(s) abaixo de 100kg:", abaixo)
print("Percentual de pesos abaixo:", round(percentual, 2), "%")