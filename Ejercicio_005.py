def eliminar_duplicados(lista):
    resultado = []
    for num in lista:
        if num not in resultado:
            resultado.append(num)
    return resultado

# Pruebas
print(eliminar_duplicados([1, 2, 2, 3, 4, 4]))  # [1, 2, 3, 4]
print(eliminar_duplicados([5, 5, 5, 6, 7]))     # [5, 6, 7]
