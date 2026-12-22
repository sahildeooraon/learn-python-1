coordinate = (10, 20)
print(coordinate)
#coordinate[0] = 15  # This will raise an error because tuples are immutable
convertible_list = list(coordinate)
convertible_list[0]=50
coordinate = tuple(convertible_list)
print(coordinate)