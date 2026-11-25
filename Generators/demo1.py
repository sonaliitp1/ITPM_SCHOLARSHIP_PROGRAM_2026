def counter():
    print("Starting")

    yield 1

    print("After first yield")

    yield 2

    print("After second yield")

    yield 3


result = counter()
print(next(result))
print(next(result))
print(next(result))
