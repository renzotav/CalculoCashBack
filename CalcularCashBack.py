def calcular_cashback(valor_compra, desconto_percentual, tipo_cliente):
    valor_final = valor_compra * (1 - desconto_percentual / 100)

    cashback_base = valor_final * 0.05

    if tipo_cliente.lower() == "vip":
        cashback = cashback_base + (cashback_base * 0.10)
    else:
        cashback = cashback_base

    if valor_final > 500:
        cashback *= 2

    return round(cashback, 2)


#Código para testar o cálculo.
"""
    def calcular_cashback(valor_compra, desconto_percentual, tipo_cliente):
    valor_final = valor_compra * (1 - desconto_percentual / 100)

    cashback_base = valor_final * 0.05

    if tipo_cliente.lower() == "vip":
        cashback = cashback_base + (cashback_base * 0.10)
    else:
        cashback = cashback_base

    if valor_final > 500:
        cashback *= 2

    return round(cashback, 2)


# Entrada de dados pelo usuário
valor_compra = float(input("Digite o valor da compra: R$ "))
desconto = float(input("Digite o desconto (%): "))
tipo_cliente = input("Digite o tipo de cliente (vip ou normal): ")

# Cálculo
cashback = calcular_cashback(valor_compra, desconto, tipo_cliente)

# Resultado
print(f"\nCashback calculado: R$ {cashback}")

"""