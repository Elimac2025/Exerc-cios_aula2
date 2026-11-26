# Exercício 12

temperatura = float(input("Temperatura (°C): ").replace(",", "."))
vibracao = float(input("Vibração (mm/s): ").replace(",", "."))

if temperatura > 80 or vibracao > 15:
    print("ALERTA: temperatura ou vibração acima do limite!")
else:
    print("Máquina operando dentro dos limites.")