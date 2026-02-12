    
while True:
    try:
        conta = float(input("Digite o valor da conta: "))

        if conta <= 0:
            print("Por favor, digite um número maior que zero!")
        else: 
            break

    except ValueError:
        print("Por favor, digite apenas números!")

def porcentagem_gorjeta(porcentagem):
    calculo_gorjeta = (porcentagem / 100) * conta
    return calculo_gorjeta

while True:
    try:
        gorjeta = float(input("Digite a porcentagem da gorjeta: "))

        if gorjeta < 10:
            print("Por favor, digite uma porcentagem maior!")
        else:
            break

    except ValueError:
        print("Por favor, digite um número valido!")

def valor_total(preco):
    total_conta = conta + porcentagem_gorjeta(gorjeta)
    return total_conta

print(f"Valor da gorjeta: R${porcentagem_gorjeta(gorjeta):.2f}")
print(f"Total a pagar: R${valor_total(conta):.2f}")

