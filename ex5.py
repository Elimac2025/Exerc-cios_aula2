# Exercício 5

litros = float(input("Quantidade de litros: ").replace(",", "."))
tipo = input("Tipo de combustível (E - Etanol, D - Diesel, G - Gasolina): ").strip().upper()

if litros <= 0:
    print("Erro: a quantidade de litros deve ser maior que zero.")
elif tipo not in ("E", "D", "G"):
    print("Erro: tipo de combustível inválido. Use E, D ou G.")
else:
   
    if tipo == "E":
        preco = 1.70
        if litros >= 15:
            taxa = 0.04
        else:
            taxa = 0.03
    elif tipo == "D":
        preco = 2.00
        if litros >= 15:
            taxa = 0.05
        else:
            taxa = 0.03
    else:
        preco = 4.50
        if litros >= 20:
            taxa = 0.03
        else:
            taxa = 0.0

    valor_desconto = preco * litros * taxa
    valor_pagar = preco * litros - valor_desconto

    print(f"\nDesconto aplicado: {taxa * 100:.0f}%")
    print(f"Valor do desconto: R$ {valor_desconto:.2f}")
    print(f"Valor a pagar: R$ {valor_pagar:.2f}")