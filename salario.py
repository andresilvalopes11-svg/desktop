cargo_1 = 'Programador de Sistemas'
cargo_2 = 'Analista de Sistemas'
cargo_3 = 'Analista de Banco de Dados'

cargo = input('Digite o seu cargo: ')

if cargo == cargo_1:
    percentual = 0.3
elif cargo == cargo_2:
    percentual = 0.2
elif cargo == cargo_3:
    percentual = 0.15
else:
    percentual = None

if percentual is not None:
    salario = float(input('Digite o valor do seu salário: '))
    aumento_salario = salario + (salario * percentual)
    print(f"O novo valor do seu salário é: {aumento_salario}")
else:
    print('Cargo Inválido!')