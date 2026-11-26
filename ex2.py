# 2) Escreva um programa que solicite o percentual de crescimento de produção de uma empresa e informe se houve um crescimento (porcentagem positiva) ou um decrescimento (porcentagem negativa)

percentual = float(input("Digite o percentual de crescimento da produção (ex.: 5 ou -3.2): ").replace(",", "."))

if percentual > 0:
    print(f"Houve CRESCIMENTO de {percentual}% na produção.")
elif percentual < 0:
    print(f"Houve DECRESCIMENTO de {abs(percentual)}% na produção.")
else:
    print("A produção permaneceu estável (0%).")