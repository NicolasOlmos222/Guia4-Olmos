def mostrar_resumen (monto_productos,costo_envio,puntos):
    print("--- RESUMEN DE COMPRA ---")
    print ("Subtotal Productos: $ " + str(monto_productos))
    print ("Costo de Envío: $ " + str(costo_envio))
    print ("Total a Pagar: $ " + str(costo_envio + monto_productos))
    print ("Puntos Ganados: $ " + str(puntos))
    print ("------------------------")