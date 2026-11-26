# Exercício 10

vendedor = input("Nome do vendedor: ")
meta = float(input("Meta mensal (R$): ").replace(",", "."))
vendido = float(input("Valor total vendido (R$): ").replace(",", "."))

if meta <= 0:
    print("Erro: a meta deve ser maior que zero.")
elif vendido < 0:
    print("Erro: o valor vendido não pode ser negativo.")
else:
    percentual = vendido / meta * 100

    if percentual < 80:
        situacao = "Abaixo da meta"
    elif percentual < 100:
        situacao = "Próximo da meta"
    elif percentual < 120:
        situacao = "Meta atingida"
    else:
        situacao = "Meta superada"

    print(f"\nVendedor: {vendedor}")
    print(f"Atingimento da meta: {percentual:.2f}%")
    print(f"Situação: {situacao}")