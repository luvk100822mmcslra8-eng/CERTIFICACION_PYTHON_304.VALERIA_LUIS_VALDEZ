#karla valeria luis valdez
 

n1 = float(input("ingresa el primer numero: "))
n2 = float(input("ingresa el segundo numero: "))
n3 = float(input("ingresa el tercer numero: "))
promedio=(n1 + n2 + n3) / 3
if promedio > 10:
        raise ValueError("El promedio no debe ser mayor a 10")
print(promedio)