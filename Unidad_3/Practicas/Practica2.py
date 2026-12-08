# Práctica 2: Mostrar los datos guardados en datos.txt

# "r" = read, solo para leer
with open("datos.txt", "r", encoding="utf-8") as archivo:
    # read() = lee todo el archivo
    contenido = archivo.read()
    print("Datos guardados:")
    print(contenido)