def verificar_idade(idade):
    if idade >= 18:
        return "Entrada liberada"
    elif idade >= 16:
        return "Autorização necessária"
    else:
        return "Negado"

idades = [12, 13, 25, 63, 47, 58]
resultados_liberados = []
resultados_negados = []
resultados_pendentes = []

# FICA PARA CASA — contadores
liberados = 0
negados = 0
pendente = 0

for idade in idades:
    resultado = verificar_idade(idade)
    if resultado == "Entrada liberada":
        liberados += 1
        resultados_liberados.append(idade)
    elif resultado == "Autorização necessária":
        pendente += 1
        resultados_pendentes.append(idade)
    else:
        negados += 1
        resultados_negados.append(idade)

print("Idades com entrada liberada:", resultados_liberados)
print("Idades com autorização necessária:", resultados_pendentes)
print("Idades negadas:", resultados_negados)

print("Total liberados:", liberados)
print("Total pendentes:", pendente)
print("Total negados:", negados)

idade = int(input("\nDigite sua idade: "))
print("Resultado:", verificar_idade(idade))