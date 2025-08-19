def devLista(*numeros):
    for element in numeros:
        yield from element

DevLista = devLista, reversed('1', '2','3','4','5','6')
print(next(DevLista))
print(next(DevLista))

