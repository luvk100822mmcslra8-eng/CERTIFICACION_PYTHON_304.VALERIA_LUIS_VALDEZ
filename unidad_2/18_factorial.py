#Karla valeria 
def factorial(numero):
    if numero < 0:
        raise ValueError("El numero no debe de ser negativo")
    elif numero == 0:
        return 1
    else:
        return numero*factorial(numero-1)
try:
    factorial(-3)
except ValueError as e:
    print("Ocurrio un error:")
print(factorial(0))
print(factorial(1))