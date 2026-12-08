"""GENERANDO UNA EXCEPCION ---KARLA VALERIA LUIS VALDEZ---"""
def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"escribe un entero ({error})")
    except ZeroDivisionError:
        print("debe haber al menos una persona")
    return None

for entrada in ("4", "cero", "0"):
    print(repartir(10, entrada))