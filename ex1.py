# 1. Escreva um programa que peça à pessoa usuária para fornecer dois números e exibir o número maior

num1 = float(input("Digite o primeiro numero: ").replace(",","."))
num2 = float(input("Digite o segundo numero: ").replace(",","."))

if num1 > num2:
    print(f"o numero mair é: {num1}")
elif num2 > num1:
    print(f"o numero maior é: {num2}")
else:
    print("os dois numeros sao iguais")