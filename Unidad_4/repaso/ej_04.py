"""GENERANDO UNA EXCEPCION ---KARLA VALERIA LUIS VALDEZ---"""
def convertir_cm_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Dato inválido")
    else:
        print(f"{centimetros / 100} m")

convertir_cm_metros("250")
convertir_cm_metros("dos")