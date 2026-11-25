def my_decorator(func):

    def wrapper(*args,**kwargs):
        print("Before Execution...")
        result = func(*args,**kwargs)
        print("After Exceution...")
        return result * 10
   
    return wrapper

@my_decorator
def add(a,b):
    return a+b

@my_decorator
def mul(a,b):
    return a*b

print(add(2,3))
print(mul(2,3))




