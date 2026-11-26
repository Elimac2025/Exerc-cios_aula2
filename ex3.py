# Escreva um programa que leia valores médios de preços de um modelo de carro por 3 anos consecutivos e exiba o valor mais alto e mais baixo entre esses três anos

preco1 = float(input("Preço médio do 1º ano: R$ ").replace(",", "."))
preco2 = float(input("Preço médio do 2º ano: R$ ").replace(",", "."))
preco3 = float(input("Preço médio do 3º ano: R$ ").replace(",", "."))

maior = max(preco1, preco2, preco3)
menor = min(preco1, preco2, preco3)

print(f"\nValor mais alto: R$ {maior:.2f}")
print(f"Valor mais baixo: R$ {menor:.2f}")