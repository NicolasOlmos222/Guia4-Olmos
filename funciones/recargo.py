def celular_recargo (monto_actual,metodo_pago):
    if metodo_pago == "tarjeta":
        recargo=monto_actual*0.10
        monto_actual+=recargo
    elif metodo_pago== "efectivo":
        recargo=monto_actual*0.15
        monto_actual-=recargo
    return monto_actual
