def crear_archivo():
    try:
        nombre = input("Escribe tu nombre: ")
        grupo = input("Escribe tu grupo: ")
        promedio = input("Escribe tu promedio: ")
        with open("datos.txt", "a", encoding="utf-8") as archivo:
            archivo.write(f"Nombre: {nombre}, Grupo: {grupo}, Promedio: {promedio}\n")
        print("Datos guardados en datos.txt")
    except Exception as e:
        print("Hubo un error:", e)

def leer_archivo():
    try:
        with open("datos.txt", "r", encoding="utf-8") as archivo:
            # read() = lee todo el archivo
            contenido = archivo.read()
            print("Datos guardados:")
            print(contenido)
    except FileNotFoundError:
        print("No existe datos.txt, primero crea el archivo con la opcion 1")

print("1.crear archivo")
print("2.leer archivo")
opcion = int(input("Introduce tu opcion (1/2): "))
if opcion == 1:
    crear_archivo()
elif opcion == 2:
    leer_archivo()
else:print("opcion no valida, solo puedes escojer 1 o 2")
