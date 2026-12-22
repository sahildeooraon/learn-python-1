# Dictionary unpacking method
a={"sahil":1,"sarthak":2,"rahul":3}
b={"rohit":4,"tillu":5,"tushar":6}
c={**a,**b}
print(c)
#loop method
d={}
for key in a:
    d[key] = a[key]

for key in b:
    d[key] = b[key]

print(d)