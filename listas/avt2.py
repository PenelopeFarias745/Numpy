vendas = []

for i in range(3):
    venda = float(input(f"Insira o número de vendas ({i+1}/3): "))
    vendas.append(venda)

total_de_vendas = sum(vendas)
quantidade_vendas = len(vendas)
maior = max(vendas)
menor = min(vendas)
media = total_de_vendas / quantidade_vendas

vendas_acima_da_media = 0
for venda in vendas:
    if venda > media:
        vendas_acima_da_media += 1

print("\n=== RELATÓRIO DE VENDAS ===")
print("Total vendido: R$", total_de_vendas)
print("Quantidade de vendas:", quantidade_vendas)
print("Maior venda: R$", maior)
print("Menor venda: R$", menor)
print("Média de vendas: R$", media)
print("Quantidade de vendas acima da média: ", vendas_acima_da_media)