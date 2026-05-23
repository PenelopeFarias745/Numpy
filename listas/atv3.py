temperaturas = []

for i in range(7):
    temperatura = float(input(f"Insira a temperatura do dia ({i+1}/7): "))
    temperaturas.append(temperatura)

media = sum(temperaturas)/len(temperaturas)
maior = max(temperaturas)
menor = min(temperaturas)

dias_quentes = 0
for temperatura in temperaturas:
    if temperatura > 30:
        dias_quentes += 1

percentual_dias_quentes = (dias_quentes/len(temperaturas))*100

print("\n=== RELATÓRIO SEMANAL ===")
print("Temperaturas da semana: ", [round(t,2) for t in temperaturas])
print("Temperatura média: ", round(media, 2), "ºC")
print("Maior temperatura: ", round(maior, 2), "ºC")
print("Menor temperatura: ", round(menor, 2), "ºC")
print("Quantidade de dias quentes (>30ºC): ", dias_quentes)
print("Percentual de dias quentes: ", round(percentual_dias_quentes, 2), "%")
