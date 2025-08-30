def pode_entrar(idade):
    return idade >= 18

while True:
    nome = input("Nome (ou digite 'sair' para encerrar): ")
    if nome.lower() == "sair":
        print("Encerrando o programa. Até mais!")
        break

    try:
        idade = int(input("Idade: "))
        if pode_entrar(idade):
            print(f"{nome}, você pode entrar.\n")
        else:
            print(f"{nome}, você não pode entrar.\n")
    except ValueError:
        print("Por favor, digite uma idade válida.\n")