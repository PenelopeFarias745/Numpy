porcentagens = []

for i in range(5):
    porcentagem = int(input(f"Insira a porcentagem de bateria restante ({i+1}/5) (%): "))
    porcentagens.append(porcentagem)

media = sum(porcentagens) / len(porcentagens)
maior = max(porcentagens)
menor = min(porcentagens)
porcentagens_abaixo = 0
porcentagens_acima = 0
for porcentagem in porcentagens:
    if porcentagem < 20:
        porcentagens_abaixo += 1
    if porcentagem > media:
        porcentagens_acima += 1
percentual_abaixo = (porcentagens_abaixo / len(porcentagens))*100

print("\n=== RELATÓRIO ===")
print("Níveis de bateria:", porcentagens)
print("Média dos níveis de bateria:", round(media, 2))
print("Maior nível de bateria:", maior, "%")
print("Menor nível de bateria:", menor, "%")
print("Porcentagens abaixo de 20%:", porcentagens_abaixo)
print("Porcentagens acima da média:", porcentagens_acima)
print("Percentual de momentos com bateria baixa:", round(percentual_abaixo, 2), "%")