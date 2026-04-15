print('*************** TABELA VERDADE *****************')
print('1. Operador AND')
print('2. Operador OR')
print('3. Operador NOT')
print('************************************************')
opcao = int(input('Escolha uma opção: '))

if opcao == 1:
    bit1 = int(input('Digite o primeiro bit (0 ou 1): '))
    bit2 = int(input('Digite o segundo bit (0 ou 1): '))
    resultado = bit1 & bit2
    print(resultado)
elif opcao == 2:
    bit1 = int(input('Digite o primeiro bit (0 ou 1): '))
    bit2 = int(input('Digite o segundo bit (0 ou 1): '))
    resultado = bit1 | bit2
    print(resultado)
elif opcao == 3:
    bit1 = int(input('Digite um bit (0 ou 1): '))
    resultado = int(not bit1)
    print(resultado)
else:
    print('Opção Inválida!')