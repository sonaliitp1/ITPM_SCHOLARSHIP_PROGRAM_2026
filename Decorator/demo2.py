def my_decorator(func):

    def wrapper():
        print("Before Execution...")
        func()
        print("After Exceution...")

    return wrapper

# my_func = my_decorator(greet)
# my_func()

# my_func1 = my_decorator(welcome)
# my_func1()


@my_decorator
def greet():
    print("Welcome to python programming...")

@my_decorator
def welcome():
    print("Welcome student...")

greet()
print("___________________________")
welcome()









   


