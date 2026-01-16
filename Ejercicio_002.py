def contar_palabras(cadena):
    cadena = cadena.strip()  # Elimina espacios al inicio y al final
    if not cadena:
        return 0
    palabras = cadena.split()  # Divide por espacios
    return len(palabras)

# Pruebas
print(contar_palabras("Python es un lenguaje de programación"))  # 5
print(contar_palabras("Hola"))  # 1
