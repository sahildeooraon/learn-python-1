def sum(a, b): 
    '''This will sum two numbers'''
    c = a + b  
    return c

#print(sum.__doc__)

def add(c, d):
    """
    Returns the sum of two numbers.

    Parameters:
    c (int): The first number.
    d (int): The second number.

    Returns:
    int: The sum of the two numbers.
    """
    return c + d

#print(add.__doc__)
help(add)