

saldo = 0.0
LIMITE_SAQUE = 500.0
VEZES_SAQUE = 3
saques_realizados = 0
extrato = ""  # Inicializa a variável extrato

print("=== Bem-vindo ao Sistema Bancário ===")

while True:
    opcao = input(''' 
Digite [1] para Depósito
Digite [2] para Saque
Digite [3] para Extrato
Digite [4] para Sair
>>> ''')

    if opcao == '1':
        print("A opção selecionada foi Depósito!")
        deposito = float(input("Digite o valor do depósito: R$"))

        if deposito <= 0:
            print(" O valor do depósito deve ser maior que zero!")
        else:
            saldo += deposito
            extrato += f" Depósito realizado no valor de R${deposito:.2f} seu saldo atual é R${saldo:.2f}\n"

    elif opcao == '2':
        print("A opção selecionada foi Saque!")
        if saques_realizados >= VEZES_SAQUE:
            print(" Limite diário de saques atingido!")
        else:
            saque = float(input("Digite o valor do saque: "))
            if saque > saldo:
                print(" Saldo insuficiente!")
            elif saque > LIMITE_SAQUE:
                print(" O valor máximo para saque é de R$500,00!")
            elif saque <= 0:
                print(" O valor do saque deve ser maior que zero!")
            else:
                saldo -= saque
                saques_realizados += 1
                print(f"✅ Saque realizado! Seu saldo atual é R${saldo:.2f}")

    elif opcao == '3':
        print("A opção selecionada foi Extrato!")
        print("========= Extrato =========")
        print("Não foram realizadas movimentações." if not extrato else extrato)

        print(f"📄 Seu saldo atual é R${saldo:.2f}")
        print("==========================")
    elif opcao == '4':
        print("Saindo... Obrigado por usar nosso sistema bancário!")
        break  # encerra o loop

    else:
        print("⚠️ Opção inválida! Tente novamente.")


