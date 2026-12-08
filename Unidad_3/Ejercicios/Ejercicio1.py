#Solicitando el dato del cliente
cliente= input("nombre:")
#Solicitamos cantidad
cantidad= int(input("cantidad:"))
#Solicitramos dato del precio
precio=float(input("precio por unidad:"))
#calculamos el subtotal
subtotal=precio*cantidad
#mostrar el subtotal
print(f"{cliente}|{subtotal}|{subtotal:.2f}")