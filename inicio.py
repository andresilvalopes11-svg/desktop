'''estatura = float(input('Digite sua estatura (em metros): '))
estatura = estatura * 100
print(f"Sua estatura é de {estatura} cm.")

deslocamento = float(input('Digite a variação do deslocamento do obejto (em metros): '))
tempo = float(input('Digite a variação do tempo do objeto (em segundos): '))
velocidade = deslocamento / tempo
print(f"A velocidade média do objeto é de: {velocidade:.2f} m/s.")'''

'''base = float(input('Digite o valor da base: '))
altura = float(input('Digite o valor da altura: '))
area = (base * altura) / 2
print(f'Área triangulo = {area: .2f}. ')'''


'''from math import pi
raio = float(input('Digite o valor do raio: '))
comprimento = 2 * pi * raio
print(f"Comp_circ = {comprimento: .2f}. ")'''

'''n1 = float(input('Digite o primeiro número: '))
n2 = float(input('Digite o segundo número: '))
soma = n1 + n2
produto = n1 * n2
print(f'A soma entre os dois números é: {soma: .2f}.')
print(f'O produto entre os dois númmeros é: {produto: .2f}. ')'''

'''vel_media = float(input('Digite a velocidade média (em km/h): '))
vel_media = vel_media / 3.6
print(f"v = {vel_media: .2f} m/s. ")'''

'''x1 = float(input('Digite a primeira coordenada (x1): '))
y1 = float(input('Digite a segunda coordenada (y1): '))
x2 = float(input('Digite a primeira coordenada (x2): '))
y2 = float(input('Digite a segunda coordenada (y2): '))
from math import sqrt
distancia = sqrt(pow(x2 -x1, 2) + pow(y2 - y1, 2))
print(f"A distância entre os dois pontos é: {distancia:.2f}. ")'''

'''a = float(input('Digite o valor de a: '))
b = float(input('Digite o valor de b: '))
c = float(input('Digite o valor de c: '))
delta = b ** 2 -4 * a * c
print(f"O valor de delta é: {delta:.2f}.")'''

'''nome = input('Digite seu nome: ')
salario_fixo = 1500
qtd_imoveis = int(input('Digite quantos imóveis você vendeu: '))
valor_total_imoveis = float(input('Digite o valor total de venda do seu(s) imóvel(s): '))
comissao = (qtd_imoveis * 200) + (0.05) * (valor_total_imoveis)
salario_final = (salario_fixo) + (comissao)
print(f"Olá {nome}, seu salário final é de: R${salario_final:.2f}")'''

'''salario_minimo_atual = float(input('Digite o valor do salário minímo atual: '))
salario_mensal_usuario = float(input('Digite o valor do seu salário mensal: '))
qtdd_salarios = salario_mensal_usuario / salario_minimo_atual
print(f"O valor calculado equivale a {qtdd_salarios:.2f} salários minímos.")'''

'''import math
num1 = int(input('Digite o primeiro número (inteiro e positivo): '))
num2 = int(input('Digite o segundo número (inteiro e positivo): '))
cubo_seg_numero = num2 ** 3
media_geometrica = math.sqrt(num1 * num2)
print(f"O cubo do segundo número é: {cubo_seg_numero}")
print(F"A média geométrica é: {media_geometrica}")'''

'''copo1 = 'laranja'
copo2 = 'acerola'
copo1, copo2 = copo2, copo1
print(copo1)
print(copo2)'''

'''letra = input('Digite a letra (F) ou a letra (M): ').upper()
if letra == 'F':
    print('F-Feminino')
elif letra == 'M':
    print('M-Masculino')
else:
    print('Sexo inválido')'''

'''valor = float(input('Digite um número: '))
if valor > 0:
    print('O número digitado é positivo!')
else:
    print('O número digitado é negativo!')'''



