def sistema_bancario(saldo=0.0, saques_realizados=0):
    print("Seja bem-vindo!")
    LIMITE_SAQUE = 500.0
    VEZES_SAQUE = 3

    opcao = input(''' 
Digite [1] para Depósito
Digite [2] para Saque
Digite [3] para Extrato
Digite [4] para Sair
>>> ''')

    if opcao == '1':
        print("A opção selecionada foi Depósito!")
        deposito = float(input("Digite o valor do depósito: "))

        if deposito <= 0:
            print("⚠️ O valor do depósito deve ser maior que zero!")
        else:
            saldo += deposito
            print(f"✅ Depósito realizado! Seu saldo atual é R${saldo:.2f}")

    elif opcao == '2':
        print("A opção selecionada foi Saque!")
        if saques_realizados >= VEZES_SAQUE:
            print("⚠️ Limite diário de saques atingido!")
        else:
            saque = float(input("Digite o valor do saque: "))
            if saque > saldo:
                print("⚠️ Saldo insuficiente!")
            elif saque > LIMITE_SAQUE:
                print("⚠️ O valor máximo para saque é de R$500,00!")
            elif saque <= 0:
                print("⚠️ O valor do saque deve ser maior que zero!")
            else:
                saldo -= saque
                saques_realizados += 1
                print(f"✅ Saque realizado! Seu saldo atual é R${saldo:.2f}")

    elif opcao == '3':
        print("A opção selecionada foi Extrato!")
        print(f"📄 Seu saldo atual é R${saldo:.2f}")

    elif opcao == '4':
        print("Saindo... Obrigado por usar nosso sistema bancário!")
        return False

    else:
        print("⚠️ Opção inválida!")

    nova_transacao = input("Deseja realizar uma nova transação? [s/n]: ")
    if nova_transacao.lower() == 's': #aqui o lower() transforma qualquer letra maiuscula em minuscula pra n ter erro
        sistema_bancario(saldo, saques_realizados)
    else:
        print("Obrigado por usar nosso sistema bancário, volte sempre!")
        return False


sistema_bancario()

