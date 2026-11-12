#function defination
def calc_sum(a,b): #parameters
    return a+b

c=calc_sum(65,84)#function call; agrument
print(c)

def print_hello():
    print("hello")
    return print

print_hello()
print_hello()
output=print_hello()
print(output)