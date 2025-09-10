saldo = 2000
saque = int(input("Digite o valor do saque: "))


status = "sucesso" if saldo >= saque else "falha"
print (f"{status} ao realizar o saque!")
