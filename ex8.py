# Exercício 8

nome = input("Nome do cliente: ")
valor = float(input("Valor da compra: R$ ").replace(",", "."))

if valor < 0:
    print("Erro: o valor da compra não pode ser negativo.")
else:
    if valor < 100:
        taxa = 0.0
    elif valor < 500:
        taxa = 0.05
    elif valor < 1000:
        taxa = 0.10
    else:
        taxa = 0.15

    desconto = valor * taxa
    total = valor - desconto

    print(f"\nCliente: {nome}")
    print(f"Desconto: {taxa * 100:.0f}% (R$ {desconto:.2f})")
    print(f"Total a pagar: R$ {total:.2f}")