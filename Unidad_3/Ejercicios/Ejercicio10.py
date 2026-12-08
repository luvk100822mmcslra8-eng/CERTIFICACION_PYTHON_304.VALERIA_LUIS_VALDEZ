import sys

if len(sys.argv) != 3:
    nombre = "Valeria Luis"
    repeticiones = 3
else:
    nombre = sys.argv[1]
    repeticiones = int(sys.argv[2])

print(f"Hola, {nombre}. Repeticiones: {repeticiones}")