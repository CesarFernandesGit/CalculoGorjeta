def calculo_gorjeta(valor_conta, percentual_gorjeta):
    valor_gorjeta = valor_conta * (percentual_gorjeta / 100)
    valor_total = valor_conta + valor_gorjeta
    return valor_gorjeta, valor_total

