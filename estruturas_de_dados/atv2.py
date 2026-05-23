produtos = []

for i in range(5):
    nome = input(f"Digite o nome do produto ({i+1}/5): ")
    nome_padronizado = nome.title().strip()
    produtos.append(nome_padronizado)
    
    produtos_unicos = set(produtos)

    total_produtos = len(produtos)
    total_unicos = len(produtos_unicos)
    repetidos = total_produtos - total_unicos

print("=== RELATÓRIO DE VENDAS ===")
print("Lista original:", ", ".join(produtos))
print("Lista sem repetição:", ", ".join(produtos_unicos))
print("Total de produtos digitados:", total_produtos)
print("Total de produtos únicos:", total_unicos)
print("Quantidade de produtos repetidos:", repetidos)

