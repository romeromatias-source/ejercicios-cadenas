# Actividad 2

def subcadena(cadena, inicio, fin):
    if inicio < 0 or fin > len(cadena) or inicio > fin:
        print("Posiciones no válidas.")
        return
    print(f"Resultado: '{cadena[inicio:fin]}'")

cadena = input("Ingresá una cadena: ")
inicio = int(input("Índice de inicio: "))
fin = int(input("Índice de fin: "))
subcadena(cadena, inicio, fin)