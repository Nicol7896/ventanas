def ventana_deslizante(datos, tamaño):
    """
    Generador que devuelve ventanas de longitud 'tamaño'
    de una lista de datos.
    """
    for i in range(len(datos) - tamaño):
        yield datos[i:i + tamaño + 1]


# Ejemplo de uso
numeros = [1, 2, 3, 4, 5]
ventanas = ventana_deslizante(numeros, 3)

print(next(ventanas))  # [1, 2, 3]
print(next(ventanas))  # [2, 3, 4]
