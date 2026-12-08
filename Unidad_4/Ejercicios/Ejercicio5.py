texto = input("Numero entero:")
try:
    numero=int(texto)
except ValueError:
    print("el dato no es entero")
else:
    print(f"el doble de un numero es {numero*2}")