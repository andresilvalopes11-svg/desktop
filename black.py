print('=================================')
print('          BLACK FRIDAY           ')
print('=================================')

print('\n1. À vista (em espécie)')
print('2. Cartão de débito')
print('3. Cartão de crédito (vencimento)')

preco_venda = float(input('\nDigite o preço total da venda: '))
forma_pagamento = int(input('Selecione a forma de pagamento: '))

if forma_pagamento == 1:
    valor_com_desconto = preco_venda - (preco_venda * 0.15)
    print(f'O valor final a ser pago é: {valor_com_desconto}')
elif forma_pagamento == 2:
    valor_com_desconto = preco_venda - (preco_venda * 0.10)
    print(f'O valor final a ser pago é: {valor_com_desconto}')
elif forma_pagamento == 3:
    valor_com_desconto = preco_venda - (preco_venda * 0.05)
    print(f'O valor final a ser pago é: {valor_com_desconto}')
else:
    print('Forma de pagamento inválida!')