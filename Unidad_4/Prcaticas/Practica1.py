
def convertir_minutos_horas(minutos):
    horas = minutos // 60
    minutos_restantes = minutos % 60
    return horas, minutos_restantes

try:
    minutos = int(input("Ingresa el numero: "))
except ValueError:
    print("Error: Ingresa un número entero válido.")
else:
    if minutos < 0:
        print("Error: no se permiten números negativos")
    else:
        horas, resto = convertir_minutos_horas(minutos)
        print(f"{minutos} minutos son {horas} horas y {resto} minutos")
finally:
    print("Programa finalizado.")