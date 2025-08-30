def verificar_idade(idade):
    if idade >= 18:
        return "Maior de idade"
    elif idade >= 0:
        return "Menor de idade"
    else:
        return "Idade inválida"

idade = int(input("Digite sua idade: "))
print(verificar_idade(idade))