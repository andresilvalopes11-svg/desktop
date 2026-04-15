num = int(input('Digite um número inteiro e positivo: '))
quadrado = num ** 2
cubo = num ** 3

if num % 2 == 0:
    print(f"O número informado é PAR! Valor do número ao quadrado: {quadrado}")
else:
    num = cubo
    print(f"O número informado é ÍMPAR! Valor do número ao cubo: {cubo}")
