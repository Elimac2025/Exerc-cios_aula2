# Exercício 7

num1 = float(input("Digite o primeiro número: ").replace(",", "."))
num2 = float(input("Digite o segundo número: ").replace(",", "."))
operacao = input("Digite a operação (+, -, * ou /): ").strip()

if operacao == "+":
    print(f"Resultado: {num1} + {num2} = {num1 + num2}")
elif operacao == "-":
    print(f"Resultado: {num1} - {num2} = {num1 - num2}")
elif operacao == "*":
    print(f"Resultado: {num1} * {num2} = {num1 * num2}")
elif operacao == "/":
    if num2 == 0:
        print("Erro: não é possível dividir por zero.")
    else:
        print(f"Resultado: {num1} / {num2} = {num1 / num2}")
else:
    print("Erro: operação inválida. Use +, -, * ou /.")