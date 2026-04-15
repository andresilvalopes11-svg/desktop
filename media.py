num1 = float(input('Digite o primeiro número (positivo): '))
num2 = float(input('Digite o segundo número (positivo): '))
print('=======================================')
print('\nMENU')
print('\n1. Média ponderada, com pesos 2 e 3, respectivamente')
print('2. Quadrado da soma dos dois números')
print('3. Cubo do menor número')

opcao = int(input('\nEscolha uma opção: '))

peso1 = 2
peso2 = 3
media_pond = ((num1 * peso1) + (num2 * peso2)) / (peso1 + peso2)
quadrado_soma = (num1 + num2) ** 2
cubo_menor1 = (num1) ** 3
cubo_menor2 = (num2) ** 3

if opcao == 1:
    print(f'A média ponderada entre {num1} e {num2} é: {media_pond}')
elif opcao == 2:
    print(f'O quadrado da soma entre {num1} e {num2} é: {quadrado_soma}')
elif opcao == 3:
    if num1 < num2:
        print(f'O primeiro número é menor e o cubo dele é: {cubo_menor1}')
    else:
        print(f'O segundo número é menor e o cubo dele é: {cubo_menor2}')
else:
    print('Opção inválida!')