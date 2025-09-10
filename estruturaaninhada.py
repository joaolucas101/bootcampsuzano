conta_normal = True
conta_universitaria = False

tipo_conta = input("Digite o tipo da conta (normal/universitaria): ")
if tipo_conta == "normal":
    saldo = 2000
    saque = int(input("Digite o valor do saque: "))
    cheque_especial = 450
    if saque <= saldo:
        print("Saque realizado com sucesso!")
    else: saque > saldo
    if saque <= saldo + cheque_especial:
        print("Saque realizado com uso do cheque especial!")


elif tipo_conta == "universitária":
    saldo = 2000
    saque = int(input("Digite o valor do saque: "))
    if saque <= saldo:
        print("Saque realizado com sucesso!")
    else: saque > saldo
    print("Saldo insuficiente para saque.")

    


