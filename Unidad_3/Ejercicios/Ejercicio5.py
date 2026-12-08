#Ejemplo  con x crear un acrchivo nuevo, si el archivo ya existe se genera un error
try:
    with open("asistente.txt", "x", encoding="utf-8") as archivo:
        archivo.write("Hola queridos alumnos del 304\n")
        archivo.write("Es un placer programar con ustedes")
        print("archivo creado")
except FileExistsError:
    print("El archivo ya existe")