def costo_boletos(cantidad):
    if  cantidad<=0:
        raise ValueError("La cantidad debe de ser positiva")
    else:
        return cantidad*60
try:
    print(costo_boleto(0))
    except ValueError as error:
        print(error)
    total=costo_boleto(8)
    print(total)