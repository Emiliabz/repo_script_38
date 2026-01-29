#Desafio de emprestimo de casa

valor_casa = float(input('Qual o valor da casa? R$ '))
salario = float(input('Qual o salÃ¡rio do comprador? R$ '))
anos_pagamento = int(input('Em quantos anos pretende pagar? '))

meses = anos_pagamento * 12
prestacao = valor_casa / meses

limite = salario * 0.30

print(f'\nPara pagar uma casa de R${valor_casa:.2f} em {anos_pagamento} anos,')
print(f'a prestaÃ§Ã£o serÃ¡ de R${prestacao:.2f}.')

if prestacao <= limite:
    print('\nEmprÃ©stimo pode ser CONCEDIDO!')
else:
    print('\nEmprÃ©stimo NEGADO! A parcela excede 30% do seu salÃ¡rio.')
