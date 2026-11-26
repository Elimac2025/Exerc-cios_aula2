# Exercício 14

valor = float(input("Valor da compra: R$ ").replace(",", "."))
resposta = input("O cliente é VIP? (S/N): ").strip().upper()

if valor < 0:
    print("Erro: o valor da compra não pode ser negativo.")
elif resposta not in ("S", "N"):
    print("Erro: responda apenas S ou N.")
else:
    vip = resposta == "S"

    if vip:
        print("\nO cliente é VIP.")
    else:
        print("\nO cliente não é VIP.")

    if valor > 500 or vip:
        desconto = valor * 0.10
        print("Desconto de 10% aplicado.")
    else:
        desconto = 0.0
        print("Sem desconto.")

    total = valor - desconto
    print(f"Total a pagar: R$ {total:.2f}")