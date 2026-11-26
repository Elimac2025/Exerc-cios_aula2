# Exercício 11

maquina = input("Nome da máquina: ")
temperatura = float(input("Temperatura atual (°C): ").replace(",", "."))


if temperatura < 40:
    estado = "Operação normal"
elif temperatura < 60:
    estado = "Atenção"
elif temperatura <= 80:
    estado = "Alerta de aquecimento"
else:
    estado = "Temperatura crítica"

print(f"\nMáquina: {maquina}")
print(f"Estado operacional: {estado}")

if temperatura > 80:
    print("ALERTA: verificar imediatamente a máquina!")