texto = input("¿Cuantos boletos nesecitas ?")
try:
    cantidad=int(texto)
    print(f"boletos solicitados:{cantidad}")
except ValueError:
    print("escribe un eror entero")
print("fin de registro")