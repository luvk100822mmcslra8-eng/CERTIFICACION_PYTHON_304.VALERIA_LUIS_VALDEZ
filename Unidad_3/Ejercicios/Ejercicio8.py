"""Intentar eliminar un archivo y avisa si el archivo no existe"""
import os
try:
    # busca el archivo en la carpeta e intenta eliminarlo
    os.remove("borrador.txt")
except FileNotFoundError:
    print("El archivo ya no existe")