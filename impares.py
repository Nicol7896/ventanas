def Gnum(limite):
    num = 1
    while num < limite:
        yield num * 1
        num +=2

impares = Gnum(10)
for x in impares:
    print(x)
