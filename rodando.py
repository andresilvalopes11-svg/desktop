'''qtdd_camisas = float(input('Digite quantas camisas foram vendidas: '))
valor_camisa = 12.50

if qtdd_camisas <= 5:
    print('O desconto é de 3%')
    print(f"O valor final a ser pago com o desconto é de R$ {(qtdd_camisas * valor_camisa) - 0.03 * 
    (qtdd_camisas * valor_camisa):.2f}")
elif qtdd_camisas <=10:
    print('O desconto é de 5%')
    print(f"O valor final a ser pago com o desconto é de R$ {(qtdd_camisas * valor_camisa) - 0.05 * 
    (qtdd_camisas * valor_camisa):.2f}")
else:
    print('O desconto é de 7%')
    print(f"O valor final a ser pago com o desconto é de R$ {(qtdd_camisas * valor_camisa) - 0.07 * 
    (qtdd_camisas * valor_camisa):.2f}")'''

'''print('*' * 48)
print('CÁLCULO DE GRANDEZAS ELÉTRICAS')
print('*' * 48)
print('1.Tensão (em volt)')
print('2.Resistência (em Ohm)')
print('3.Corrente (em Ampére)')
print('*' * 48)
grandeza = int(input('\nQual grandeza deseja calcular? '))

if grandeza == 1:
    resistencia = float(input('\nDigite o valor da resistência: '))
    corrente = float(input('Digite o valor da corrente: '))
    tensao_final = resistencia * corrente
    print(f'O valor da Tensão (U) é igual a: {tensao_final:.2f}')
elif grandeza == 2:
    tensao = float(input('Digite o valor da tensão: '))
    corrente = float(input('Digite o valor da corrente: '))
    resistencia_final = tensao / corrente
    print(f'O valor da Resistência (Ohm) é igual a: {resistencia_final:.2f}')
elif grandeza == 3:
    tensao = float(input('Digite o valor da tensão: '))
    resistencia = float(input('Digite o valor da resistência: '))
    corrente_final = tensao / resistencia
    print(f'O valor da Corrente (A) é igual a: {corrente_final:.2f}')
else:
    print('ERRO! Você não escolheu nenhuma grandeza. ')'''

'''import math
print('*' * 24)
print('FORMAÇÃO DE UM TRIÂNGULO')
print('*' * 24)

x1 = float(input('Digite a coordenada x1: '))
y1 = float(input('Digite a coordenada y1: '))
x2 = float(input('Digite a coordenada x2: '))
y2 = float(input('Digite a coordenada y2: '))
x3 = float(input('Digite a coordenada x3: '))
y3 = float(input('Digite a coordenada y3: '))

lado1 = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print(f'O lado 1 do triângulo tem valor: {lado1:.2f}')
lado2 = math.sqrt((x3 - x2) ** 2 + (y3 - y2) ** 2)
print(f'O lado 2 do triângulo tem valor: {lado2:.2f}')
lado3 = math.sqrt((x3 - x1) ** 2 + (y3 - y1) ** 2)
print(f'O lado 3 do triângulo tem valor: {lado3:.2f}')

if lado1 == 0 or lado2 == 0 or lado3 == 0:
    print('ERRO! nenhum dos lados pode ser igual a 0.')
elif lado1 > (lado2 + lado3) or lado2 > (lado1 + lado3) or lado3 > (lado2 + lado1):
    print(f"(ERRO) Um dos lados é maior que a soma dos outros dois!")
elif lado1 < abs(lado2 - lado3) or lado2 < abs(lado3 - lado1) or lado3 < abs(lado2 - lado1):
    print(f'Um dos lados é menor que a diferença absoluta dos outros dois!')
elif lado1 == lado2 and lado2 == lado3 and lado1 == lado3:
    print(f'O triângulo formado é EQUILÁTERO!')
elif lado1 != lado2 and lado2 != lado3  and lado1 != lado3:
    print(f'O triângulo formado é ESCALENO!')
else:
    print(f'O triâgulo formado é iSÓSCELES!')'''

print('Estatura em ordem decrescente')

alt1 = float(input('Digite a altura da 1° pessoa (em metros): '))
alt2 = float(input('Digite a altura da 2° pessoa (em metros): '))
alt3 = float(input('Digite a altura da 3° pessoa (em metros): '))

mais_alto = alt1
est_media = alt1
mais_baixo = alt1

if alt1 > alt2 and alt1 > alt3:
    mais_alto = alt1
    if alt2 > alt3:
        est_media = alt2
        mais_baixo = alt3
    else:
        est_media = alt3
        mais_baixo = alt2
elif alt2 > alt1 and alt2 > alt3:
    mais_alto = alt2
    if alt1 > alt3:
        est_media = alt1
        mais_baixo = alt3
    else:
        est_media = alt3
        mais_baixo = alt1
else:
    mais_alto = alt3
    if alt1 > alt2:
        est_media = alt1
        mais_baixo = alt2
    else:
        est_media = alt2
        mais_baixo = alt1

print(f'{mais_alto}m, {est_media}m, {mais_baixo}m. ' )