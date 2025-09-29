opcao = -1
while opcao != 0:
    opcao = int(input("[1] sacar\n[]extrato\n[0] sair\n"))
    if opcao == 1:
        print("sacando...")
    elif opcao == 2:
        print("exibindo extrato...")
else:
    print ("até a próxima!")
