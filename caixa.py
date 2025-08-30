def mostrar_produtos():
    produtos = {
        "1": ("Sanduíche", 15.0),
        "2": ("Suco", 7.5),
        "3": ("Bolo", 12.0),
        "4": ("Café", 5.0)
    }
    print("\nProdutos disponíveis:")
    for codigo, (nome, preco) in produtos.items():
        print(f"{codigo} - {nome}: R$ {preco:.2f}")
    return produtos

def escolher_produto(produtos):
    escolha = input("Escolha o produto pelo número (ou 'sair' para encerrar): ")
    if escolha.lower() == "sair":
        return None, None
    if escolha not in produtos:
        print("Produto inválido.")
        return None, None
    try:
        quantidade = int(input("Quantidade desejada: "))
        if quantidade <= 0:
            print("Quantidade inválida.")
            return None, None
    except ValueError:
        print("Quantidade inválida.")
        return None, None
    nome, preco = produtos[escolha]
    total = preco * quantidade
    return nome, total

def simulador_caixa():
    print("🛒 Bem-vindo ao Simulador de Caixa!")
    nome = input("Digite seu nome: ")
    try:
        saldo = float(input("Digite seu saldo disponível: R$ "))
    except ValueError:
        print("Saldo inválido. Encerrando.")
        return

    produtos = mostrar_produtos()

    while saldo > 0:
        nome_produto, total = escolher_produto(produtos)
        if nome_produto is None:
            continue

        print(f"\n{nome}, total da compra de {nome_produto}: R$ {total:.2f}")
        if saldo >= total:
            saldo -= total
            print(f"Compra aprovada! Saldo restante: R$ {saldo:.2f}")
        else:
            print("Saldo insuficiente para essa compra.")

        continuar = input("Deseja comprar outro produto? (s/n): ").lower()
        if continuar != "s":
            break

    print(f"\nObrigado, {nome}! Seu saldo final é R$ {saldo:.2f}")