# Exercício 9

maquina = input("Nome da máquina: ")
potencia = float(input("Potência (kW): ").replace(",", "."))
horas = float(input("Horas de funcionamento: ").replace(",", "."))

if potencia < 0 or horas < 0:
    print("Erro: potência e horas não podem ser negativas.")
else:
    consumo = potencia * horas

    if consumo < 100:
        classificacao = "Baixo consumo"
    elif consumo < 300:
        classificacao = "Consumo moderado"
    else:
        classificacao = "Alto consumo"

    print(f"\nMáquina: {maquina}")
    print(f"Consumo: {consumo:.2f} kWh")
    print(f"Classificação: {classificacao}")