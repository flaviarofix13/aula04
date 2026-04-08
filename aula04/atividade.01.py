valor = float(input("informe o valor: "))

if valor > 250:
    desconto = valor * 0.16
    valor_novo = valor - desconto
    print (f" o valor total a pagar {valor_novo}" )
else:
    print(f' sem desconto. valor a pagra: {valor}')


    #oerador AND e OR
    usuario = input (" Nome: ")
    senha = input (" Senha: ")

    if usuario == " admin " or senha ==" 1234":
        print ( "login realizado com sucesso")
    else:
        print(" Usuario ou senha incorretos ")