valor = float( input (" informe o valor: "))
forma_pagamento = input (" forma de pagamneto: ").lower ()

if valor > 250 and forma_pagamento == " à vista":
    desconto = valor * 0.16
    valor_novo = valor -desconto
    print ( f' o valor do desconto {valor_novo} )')
else:
    print ( f" sem desconto.Valor a pagar: {valor}")