def verifica_pagamento(forma, valor):
    forma = forma.lower()
    if forma == "cartao" and valor > 20:
        return "Aceito!"
    elif forma == "pix" and valor > 0:
        return "Aceito!"
    elif forma == "dinheiro" and valor == 10:
        return "Aceito!"
    else:
        return "Não aceito."

for i in range(1, 4):
    print(f"\nPedido {i}")
    forma = input("Forma de pagamento (cartao, pix ou dinheiro): ")
    try:
        valor = float(input("Valor do pedido: "))
        resultado = verifica_pagamento(forma, valor)
        print("Resultado:", resultado)
    except ValueError:
        print("Valor inválido. Digite um número.")