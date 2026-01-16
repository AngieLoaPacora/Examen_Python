# 1. Verificación de Números Primos

def exprimo(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# 2. Contar Palabras en una Cadena

def contar_palabras(cadena):
    cadena = cadena.strip()  # Elimina espacios al inicio y al final
    if not cadena:
        return 0
    palabras = cadena.split()  # Divide por espacios
    return len(palabras)


# 3. Suma de Elementos en una Lista

def sumar_lista(lista):
    total = 0
    for num in lista:
        total += num
    return total


# 4. Invertir una Cadena

def invertir_cadena(cadena):
    invertida = ""
    for char in cadena:
        invertida = char + invertida
    return invertida


# 5. Eliminar Elementos Duplicados en una Lista

def eliminar_duplicados(lista):
    resultado = []
    for num in lista:
        if num not in resultado:
            resultado.append(num)
    return resultado


# Pruebas automáticas de todas las funciones

print("1. Verificación de Números Primos")
print(exprimo(5))   # True
print(exprimo(10))  # False
print(exprimo(1))   # False
print(exprimo(2))   # True

print("\n2. Contar Palabras en una Cadena")
print(contar_palabras("Python es un lenguaje de programación"))  # 5
print(contar_palabras("Hola"))  # 1
print(contar_palabras("   Espacios al inicio y final   "))  # 6

print("\n3. Suma de Elementos en una Lista")
print(sumar_lista([1, 2, 3, 4]))  # 10
print(sumar_lista([5, 10, 15]))   # 30
print(sumar_lista([]))            # 0

print("\n4. Invertir una Cadena")
print(invertir_cadena("python"))  # "nohtyp"
print(invertir_cadena("curso"))   # "osruc"
print(invertir_cadena(""))        # ""

print("\n5. Eliminar Elementos Duplicados en una Lista")
print(eliminar_duplicados([1, 2, 2, 3, 4, 4]))  # [1, 2, 3, 4]
print(eliminar_duplicados([5, 5, 5, 6, 7]))     # [5, 6, 7]
print(eliminar_duplicados([]))                  # []
