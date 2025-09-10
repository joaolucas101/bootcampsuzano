curso = "curso de python"
nome_curso = curso
saldo, limite = 200, 200

curso is nome_curso
# ele diz se os dois apontam para o mesmo objeto na memória
curso is not nome_curso
# nesse caso, ele diz se os dois não apontam para o mesmo objeto na memória

saldo is limite

print(saldo is limite)
print(saldo is not limite)