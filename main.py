print("Estudo Dirigido 002 iniciado.")

# Importa as funções dos arquivos separados
from jogo import jogo_adivinha
from caixa import simulador_caixa

print("Estudo Dirigido 002 - Simulador de Caixa\n")
simulador_caixa()



while True:
    print("\nEscolha uma opção:")
    print("1 - Jogo da Adivinhação")
    print("2 - Simulador de Caixa")
    print("0 - Sair")

    escolha = input("Digite o número da opção: ")

    if escolha == "1":
        print("\nBem-vindo ao Jogo da Adivinhação!")
        jogo_adivinha()
    elif escolha == "2":
        print("\nEstudo Dirigido 002 - Simulador de Caixa")
        simulador_caixa()
    elif escolha == "0":
        print("Encerrando o programa. Até mais!")
        break
    else:
        print("Opção inválida. Tente novamente.")