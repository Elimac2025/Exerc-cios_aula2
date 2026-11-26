# Exercício 15

temperatura = float(input("Temperatura (°C): ").replace(",", "."))
umidade = float(input("Umidade (%): ").replace(",", "."))

if temperatura > 35 and umidade < 30:
    print("ALERTA: temperatura alta e umidade baixa!")
else:
    print("Condições dentro do normal.")