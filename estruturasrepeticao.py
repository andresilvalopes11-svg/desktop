'''n = int(input('Digite a quantidade de números que quer utilizar na média: '))
soma = 0
for i in range(n):
    num = float(input(('Digite o valor dos números: ')))
    soma += num
media = soma / n
print(f'A média dos números é: {media:.2f}')'''



'''print('Informe 5 números inteiros e positivos! ')

pares = 0
for i in range(5):
    num = int(input('Digite o número a ser analisado: '))
    if num % 2 == 0:
        pares = pares + 1
print(f'A quantidade de números pares é: {pares}')'''

a = int(input('Digite o primeiro número inteiro (A): '))
b = int(input('Digite o segundo número inteiro (B): '))
soma = 0
if a < b:
    for i in range(a, b + 1):
        soma += i
    print(soma)
else:
    print('ERRO!')




