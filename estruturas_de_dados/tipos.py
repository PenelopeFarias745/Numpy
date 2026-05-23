lista = [1, 2, 3] 


dicionario = {
    "key1": "value1",
    "key2": "value2"
}


tupla1 = (1, 2, 3) # Imutável, permite elementos repetidos, tem indexação (tupla[0]), ordenado
tupla2 = tuple(1, 2, 3) # Função: garantir segurança dos dados
# Principais métodos:
tuple.count()
tuple.index()

set1 = {1, 2, 3} # Mutável, NÃO permite elementos repetidos, sem indexação, não necessariamente ordenado (ordena números em ordem crescente caso estejam fora de ordem)
set2 = set(1, 2, 3) # Funções: eliminar elementos repetidos, realizar operações matemáticas
# Principais métodos
set.add()
set.remove()
set.union