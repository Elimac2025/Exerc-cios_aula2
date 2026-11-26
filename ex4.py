# 4. Escreva um programa que pergunte o preço de três produtos e indique qual o produto com menor preço

nome1 = input("Nome do produto 1: ")
preco1 = float(input(f"Preço de {nome1}: R$ ").replace(",", "."))

nome2 = input("Nome do produto 2: ")
preco2 = float(input(f"Preço de {nome2}: R$ ").replace(",", "."))

nome3 = input("Nome do produto 3: ")
preco3 = float(input(f"Preço de {nome3}: R$ ").replace(",", "."))

if preco1 <= preco2 and preco1 <= preco3:
    produto, preco = nome1, preco1
elif preco2 <= preco1 and preco2 <= preco3:
    produto, preco = nome2, preco2
else:
    produto, preco = nome3, preco3

print(f"\nO produto com menor preço é: {produto} (R$ {preco:.2f})")