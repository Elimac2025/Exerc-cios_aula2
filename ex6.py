# Exercício 6

vendas_2022 = float(input("Quantidade de vendas em 2022: ").replace(",", "."))
vendas_2023 = float(input("Quantidade de vendas em 2023: ").replace(",", "."))

if vendas_2022 <= 0 or vendas_2023 < 0:
    print("Erro: as vendas de 2022 devem ser maiores que zero e as de 2023 não podem ser negativas.")
else:
    variacao = (vendas_2023 - vendas_2022) / vendas_2022 * 100
    print(f"\nVariação percentual: {variacao:.2f}%")

    if variacao > 20:
        print("Sugestão: bonificação para o time de vendas.")
    elif variacao >= 2:
        print("Sugestão: pequena bonificação para o time de vendas.")
    elif variacao >= -10:
        print("Sugestão: planejamento de políticas de incentivo às vendas.")
    else:
        print("Sugestão: corte de gastos.")