def calcular(precio1, precio2, precio3):
    calcular = (precio1 + precio2 + precio3)
    return calcular 
def calcular_Iva(calcular):
    calcular_Iva = (calcular * 0.16)
    return calcular_Iva
def VentaTotal(calcular, calcular_Iva):
    VentaTotal = (calcular + calcular_Iva)
    return VentaTotal

subtotal = calcular(100,200,300)
iva = calcular_Iva(subtotal)
total = VentaTotal(subtotal,iva)

print(f"La suma total es:{subtotal}")
print(f"El IVA es:{iva}")
print(f"La venta total con Iva es: {total}")