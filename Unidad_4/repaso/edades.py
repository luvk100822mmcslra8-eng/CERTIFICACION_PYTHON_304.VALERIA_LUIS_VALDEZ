"""GENERANDO UNA EXCEPCION ---KARLA VALERIA LUIS VALDEZ---"""
def validar_edad(edad):
    if not 0 <= edad <= 120:
        raise ValueError("La edad debe ser 0 y 120")
    return edad
print(validar_edad(15))
print(validar_edad(20))