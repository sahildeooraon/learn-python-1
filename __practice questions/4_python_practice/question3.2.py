num=[1,2,3,4,5]
sqr=map(lambda x:x*x,num)
print(list(sqr))


num1=[1,2,3,4,5]
sqr1=lambda y:y*y
print(list(map(sqr1,num1)))