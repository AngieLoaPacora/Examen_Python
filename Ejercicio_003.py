def sumar_lista(lista):
    total = 0
    for num in lista:
        total += num
    return total

# Pruebas
print(sumar_lista([1, 2, 3, 4]))  # 10
print(sumar_lista([5, 10, 15]))   # 30
