MAIOR_IDADE = 18
IDADE_ESPECIAL = 12
idade = int(input("Digite sua idade: "))
if idade >= MAIOR_IDADE:
    print("Você é maior de idade pode tirar cnh.")
else:
    print("Você é menor de idade.")

if idade >= MAIOR_IDADE:
    print("Você é maior de idade pode tirar cnh.")
elif idade >= IDADE_ESPECIAL:
    print("Você é menor de idade, mas pode fazer aulas teóricas.")
else:
    print("Você é menor de idade.")