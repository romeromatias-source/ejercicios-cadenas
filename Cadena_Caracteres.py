# Actividad 1

def contar_letra(letra, cadena):
    letra = letra.lower()
    cadena = cadena.lower()
    contador = 0
    for caracter in cadena:
        if caracter == letra:
            contador += 1
    return contador

letra = input("Ingresá una letra: ")
cadena = input("Ingresá una cadena: ")
resultado = contar_letra(letra, cadena)
print(f"La letra '{letra}' aparece {resultado} vez/veces en el texto.")