nums = [1, 2, 3, 4]
even = list(filter(lambda x: x % 2 == 0, nums))
print(even)

nums = [1, 2, 3]
result = list(map(lambda x: x * 2, nums))
print(result)


def cube(x):
    return x ** 3


print(cube(3))


def cube(x): return x ** 3


print(cube(3))
