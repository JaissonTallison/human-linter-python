def calcular_media(notas):
    soma = 0
    for i in range(len(notas)):
        soma += notas[i]
    media = soma / (len(notas) - 1)
    return media
