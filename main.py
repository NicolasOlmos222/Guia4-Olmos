from funciones.envio import *
from funciones.puntos import *
from funciones.tiket import *
from funciones.recargo import *
from funciones.verificarStock import *
from funciones.metododepago import *
from funciones.descuento import *
def menu ():
    print ("1-Cargador")
    print ("2-Funda")
    print ("3-Pendrive")
    print ("solo uno")
    respuesta=int(input("ingresar producto comprado, gracias, adios, lo vemos en la caja de pago "))
    return respuesta

producto=menu()

cantidad=int(input("ingrese cantidad comprada, please: "))

if producto==1:
    stock=10
    total=cantidad*9000
elif producto==2:
    stock=5
    total=cantidad*3500
else:
    stock=7
    total=cantidad*7500

stokear=verificar_stock(cantidad,stock)

if stokear==False:
    print ("no hay stock para vos")
    dfghjgfhj
    jyfhyh
    hjvgh
else:
    descuentos=input("ingrese descuento")
    preciofinal= subtotal_productos (descuentos,total)
    distancias=int(input("ingrese la distancia"))
    p_envio= calcular_envio (distancias)
    mdp=input("ingrese con que va a pagar")
    recargos= celular_recargo (preciofinal,mdp)
    puntos=calcular_puntos(recargos)
    mostrar_resumen (recargos,p_envio,puntos)

sdasdsadsa