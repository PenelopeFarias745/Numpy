horas_dormidas = []

for i in range(5):
    hora_dormida = float(input(f"Insira a duração do sono ({i+1}/5) (hrs): "))
    horas_dormidas.append(hora_dormida)

media = sum(horas_dormidas) / len(horas_dormidas)
maior = max(horas_dormidas)
menor = min(horas_dormidas)

abaixo = 0
for hora_dormida in horas_dormidas:
    if hora_dormida > 6:
        abaixo += 1

sono_insuficiente = (abaixo / len(horas_dormidas))*100

print("\n=== RELATÓRIO ===")
print("Horas dormidas:", horas_dormidas)
print("Média de horas de sono:", round(media, 2), "hrs")
print("Maior horas dormidas:", maior, "hrs")
print("Menor horas dormidas:", menor, "hrs")
print("Dias com menos de 6hrs de sono:", abaixo)
print("Percentual de dia com sono insuficiente:", round(sono_insuficiente, 2), "%")