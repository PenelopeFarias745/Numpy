categorias = ("Tecnologia", "Acessório", "Gamer")
produtos = []

for i in range(5):
    nome = input("Registre o nome do produto: ")
    nome_padronizado = nome.lower().strip()
    preco = float(input("Registre o preço do produto: "))
    categoria = input("Indique em qual categoria o produto está (tecnologia, acessório ou gamer): ").title().strip()
    if categoria not in categorias:
        print("Categoria inválida. Digite novamente.")
    produto = {
        "nome": nome_padronizado,
        "preco": preco,
        "categoria": categoria 
    }
    produtos.append(produto)

faturamento_total = 0
nomes = []
contagem_categorias = {
    "tecnologia": 0,
    "acessorio": 0,
    "gamer": 0
}

for produto in produtos:
    preco = produto["preco"]
    categoria = produto["categoria"]
    faturamento_total += preco 
    nomes.append(produto["nome"])

    if categoria in contagem_categorias:
        contagem_categorias[categoria] += 1

nomes_unicos = set(nomes)

print("\n=== RELATÓRIO DE VENDAS ===")
print("\nProdutos cadastrados: ")
for nome in nomes:
    print(nome)
print("\nCategorias disponíveis:", categorias)
print("\nProdutos únicos: ", nomes_unicos)
print("\nQuantidade de produtos diferentes: ", len(nomes_unicos))
print("\nQuantidade de produtos por categoria: ")
for cat in contagem_categorias:
    print(cat, ":", contagem_categorias[cat])
print("\nFaturamento total: R$", round(faturamento_total, 2))
