habitos = ("estudo", "exercício", "lazer")
registros = []

for i in range(5):

    dia = input("Insira o dia do registro: ")

    horas_gastas = int(input("Insira a quatidade de horas gastas: "))

    habito = input("Indique qual é o tipo de hábito do registro (estudo, exercício ou lazer): ").lower().strip()
    if habito not in habitos:
        print("Hábito inválido.")
    registro = {
        "dia": dia,
        "horas_gastas": horas_gastas,
        "habito": habito
    }
    registros.append(registro)

total_horas = 0
habitos_lista = []
horas_por_habito = {
    "estudo": 0,
    "exercício": 0,
    "lazer": 0
}

for registro in registros:
    horas_gastas = registro["horas_gastas"]
    total_horas += horas_gastas
    habitos_lista.append(registro["habito"])

    if registro["habito"] in horas_por_habito:
        horas_por_habito[registro["habito"]] += horas_gastas

media_horas_por_dia = horas_gastas / len(registros)
habitos_unicos = set(habitos_lista)
habito_com_mais_horas = ""
maior = 0

for horas in horas_por_habito:
    if horas_por_habito[horas] > maior:
        maior = horas_por_habito[horas]
        habito_com_mais_horas = horas

print("=== ORGANIZADOR DE HÁBITOS ===")
print("Registros: ")
for registro in habitos_lista:
    print(registro)
print("Total de horas: ", total_horas, "hrs")
print("Média de horas por dia: ", media_horas_por_dia, "hrs")
print("Hábitos únicos: ", habitos_unicos)
print("Quantidade de hábitos diferentes: ", len(habitos_lista))
print("Total de horas por tipo de hábito: ")
for hora in horas_por_habito:
    print(hora)
print("Hábito com mais horas acumuladas: ", habito_com_mais_horas)
