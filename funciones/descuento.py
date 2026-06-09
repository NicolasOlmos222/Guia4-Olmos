def subtotal_productos (codigo,precio):
    if codigo=="PROAPROA" or "proaproa":
        total= (precio*25)//100
    elif codigo=="PROA2026" or "proa2026":
        total= (precio*15)//100
    elif codigo=="BELGRANO" or "belgrano":
        total= (precio*50)//100
    return total