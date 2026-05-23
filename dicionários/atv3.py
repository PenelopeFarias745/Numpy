produto = {
    "produto": "Mouse",
    "preco": 50,
    "quantidade": 3

}

print("=== RELATÓRIO ===")
print("Produto:", produto["produto"])
valor_total = produto["preco"] * produto["quantidade"]
print(f"Valor total: R$ {valor_total:.2f}")