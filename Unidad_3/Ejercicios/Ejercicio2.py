#Gaurdar el texto"teclado" en una bariable producto
producto="teclado"
#Declaramos variable y precio y le asignamos 83.30
precio=83.30
#declaramos la variable total
total=precio*3
#declaramos la variable descuento
descuento=0.15
#mostramos el resultado en pantalla
print(f"{producto}:${total:.2f}")
#MOSTRAMOS EL RESULTADO EN PANTALLA
print(f"{producto}:${total:.2f}")
#MOSTRAMOS EL RESULTADO EN LA PANTALLA CON f-stoingy formato
print("{}:$ {:.2f}".format(producto,total))
print("Descuento:",format(descuento,".0%"))
print("{}:$ {:.2f}".format(producto,descuento))
