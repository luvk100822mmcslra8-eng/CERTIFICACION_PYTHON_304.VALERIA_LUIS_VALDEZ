def calcular_promedio(*calificaciones):
    return sum(calificaciones)/len(calificaciones)
cal1 = float(input("Cal 1: "))
cal2 = float(input("Cal 2: "))
cal3 = float(input("Cal 3: "))
cal4 = float(input("Cal 4: "))
print(calcular_promedio(cal1, cal2, cal3, cal4))
