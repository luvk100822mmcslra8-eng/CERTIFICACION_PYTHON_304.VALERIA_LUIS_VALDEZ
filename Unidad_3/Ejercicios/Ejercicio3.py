#Definir texto con base{}
plantilla="{}|subtotal|{}"
cliente="Vale"
subtotal=300.60
exprecion=plantilla.format(cliente,subtotal)
print(exprecion)