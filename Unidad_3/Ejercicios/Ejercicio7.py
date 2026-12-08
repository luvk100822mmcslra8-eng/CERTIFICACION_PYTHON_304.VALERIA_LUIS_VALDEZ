"""Demuestra como crear, verificar y eliminar un archivo de prueba"""
import os
from tempfile import TemporaryDirectory
# crea una carpeta temporal que se limpia al salir del bloque with
with TemporaryDirectory() as carpeta:
    # construye la ruta de borrador txt dentro de la carpeta temporal
    ruta = os.path.join(carpeta, "borrador.txt")
    # el modo x crea un archivo nuevo y evita sobreescribirlo
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion")
    # exists() comprueba si la ruta existe y isfile
    # si el archivo existe
    print("Existe", os.path.exists(ruta))
    print("el archivo", os.path.isfile(ruta))
    # el bloque with open() ahora ya se puede eliminar
    os.remove(ruta)
    print("Aun existe", os.path.exists(ruta))