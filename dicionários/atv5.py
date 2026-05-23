vendas = [
    {"produto": "Mouse", "preco": 50, "quantidade": 2},
    {"produto": "Teclado", "preco": 120, "quantidade": 1},
    {"produto": "Fone", "preco": 80, "quantidade": 3}
]

maior_valor = 0
faturamento_total = 0

print("=== RELATÓRIO DE VENDAS ===")

for venda in vendas:
    valor_total = venda["preco"] * venda["quantidade"]
    print("\nProduto:", venda["produto"])
    print(f"Valor total da venda: R${valor_total:.2f}\n")

    faturamento_total += valor_total

    if valor_total > maior_valor:
        maior_valor = valor_total
        
print(f"Faturamento total: R${faturamento_total:.2f}")
print(f"Maior valor: R${maior_valor:.2f}")

    