def Gnum(limite):
    num = 4
    while num < limite:
        yield num * 1
        num += 4

tabla = Gnum(30)
for x in tabla:
    print(x)