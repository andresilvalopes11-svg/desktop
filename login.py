usuario_1 = 'procopio'
senha_1 = 12345
usuario_2 = 'paiva'
senha_2 = 54321

usuario = input('Digite o login: ')

if usuario == usuario_1:
    senha = int(input('Digite a senha: '))
    if senha == senha_1:
        print('Login bem sucedido!')
    else:
        print('Falha ao fazer o login, verfique a senha e tente novamente.')
elif usuario == usuario_2:
    senha = int(input('Digite a senha: '))
    if senha == senha_2:
        print('Login bem sucedido!')
    else:
        print('Falha ao fazer o login, verfique a senha e tente novamente.')
else:
    print('Login inválido!')