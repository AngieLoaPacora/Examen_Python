def invertir_cadena(cadena):
    invertida = ""
    for char in cadena:
        invertida = char + invertida
    return invertida

# Pruebas
print(invertir_cadena("python"))  # "nohtyp"
print(invertir_cadena("curso"))   # "osruc"
