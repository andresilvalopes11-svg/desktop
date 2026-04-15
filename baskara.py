import math

a = float(input('Digite o valor de a: '))
b = float(input('Digite o valor de b: '))
c = float(input('Digite o valor de c: '))

delta = b ** 2 -4 * a * c
print(f'O valor de delta é {delta}.')

if delta < 0:
    print('Não existe raízes reais.')
else:
    raiz_delta = math.sqrt(delta)
    print(f'A raíz de delta é {raiz_delta}')
    x1 = (-b + raiz_delta) / 2 * a
    print(f"O valor de x1 é: {x1}")
    x2 = (-b - raiz_delta) / 2 * a
    print(f"O valor de x2 é: {x2}")