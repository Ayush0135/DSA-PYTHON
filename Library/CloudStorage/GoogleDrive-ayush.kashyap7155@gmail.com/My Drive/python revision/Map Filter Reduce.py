#MAP

num = [1, 2, 3, 4, 5]
result = list(map(lambda x: x**2, num))
print("map",result)
#filters
filters = list(filter(lambda x: x%2 == 0, num))
print("filters", filters)
#reduce
from functools import reduce
product = reduce(lambda x, y: x*y, num)
print("reduce", product)


#without lambda
def square(x):
    return x**2
result = list(map(square, num))
print("map without lambda", result)
