def calcular_envio(distancia):
    if distancia <= 5:
        return 2000
    else:
        diferencia = distancia - 5
        total = 2000 + 500 * diferencia
        return total
    