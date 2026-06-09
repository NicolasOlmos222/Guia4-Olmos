def calcular_puntos (monto_final_abonado):
    total=monto_final_abonado//1000
    puntos=total*5
    if puntos <=50:
        return puntos
    else:
        return 50