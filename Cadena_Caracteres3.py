# Actividad 3

def char_at(cadena, posicion):
    if posicion < 0 or posicion >= len(cadena):
        print("Posición no válida.")
        return
    print(f"Carácter en posición {posicion}: '{cadena[posicion]}'")

cadena = input("Ingresá una cadena: ")
posicion = int(input("Ingresá una posición: "))
char_at(cadena, posicion)