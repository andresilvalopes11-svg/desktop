altura_1 = float(input('Digite a altura 1: '))
altura_2 = float(input('Digite a altura 2: '))
altura_3 = float(input('Digite a altura 3: '))

if altura_1 == altura_2 or altura_2 == altura_3 or altura_1 == altura_3:
    print('Há pelo menos duas pessoas com a mesma altura!')
else:
    if altura_1 > altura_2 and altura_1 > altura_3:
        mais_alto = altura_1
        print(f'A maior altura é: {mais_alto}')
    elif altura_2 > altura_1 and altura_2 > altura_3:
        mais_alto = altura_2
        print(f'A maior altura é: {mais_alto}')
    else:
        altura_3 > altura_1 and altura_3 > altura_2
        mais_alto = altura_3
        print(f'A maior altura é: {mais_alto}')