def calcular_recargo(metodo_pago, monto_actual):
    if metodo_pago == "tarjeta":
        monto_actual= monto_actual + monto_actual*0.10
    elif metodo_pago == "efectivo":
        monto_actual= monto_actual*0.85
    return monto_actual

