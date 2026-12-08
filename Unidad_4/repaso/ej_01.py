"""GENERANDO UNA EXCEPCION ---KARLA VALERIA LUIS VALDEZ---"""
def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return "No se puede convertir a numero"

print(convertir("ocho"))
print(convertir("8"))