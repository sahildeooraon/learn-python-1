def add(a, b, c=0): #c here is a default argument means that it is not nessary to write c in funtion.
    x = a + b + c
    return x


d = add(3, 5, 2)
print(d)

c1 = add(b=5, a=3)