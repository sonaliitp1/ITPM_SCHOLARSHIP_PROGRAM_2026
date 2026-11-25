def numbers():
    yield 10
    yield 20
    yield 30

gen = numbers()

print(next(gen))  # 10
print(next(gen))  # 20
print(next(gen))  # 30
try:
    print(next(gen))
except StopIteration:
    print("Generator completed")
    print("Further execution continue...")

