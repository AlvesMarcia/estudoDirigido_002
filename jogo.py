def jogo_adivinha():
    segredo = 7
    tentativas = 0

    while True:
        try:
            chute = int(input("Adivinhe o número (0–10): "))
            tentativas += 1

            if chute == segredo:
                print(f"Acertou! Número de tentativas: {tentativas}")
                break
            elif chute < segredo:
                print("Muito baixo!")
            else:
                print("Muito alto!")
        except ValueError:
            print("Por favor, digite um número válido.")