vendas = [
    ["Mouse", 50, 2],
    ["Teclado", 120, 1],
    ["Fone", 80, 3]
]

for venda in vendas:
    produto = venda[0]
    preco = venda[1]
    quantidade = venda[2]

    total = preco*quantidade

    print("Produto:", produto)
    print("Total:", total)
    print()

vendas2 = [
    {"produto": "Mouse", "preco": 50, "quantidade": 2},
    {"produto": "Teclado", "preco": 120, "quantidade": 1},
    {"produto": "Fone", "preco": 80, "quantidade": 3}
]

for venda in vendas2:
    total = venda["preco"] * venda["quantidade"]

    print("Produto:", venda["produto"])
    print("Total:", total)
    print()
