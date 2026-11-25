# A function can be assigned to a variable

def greet():
     print("Hello")

fun = greet 

fun()

# A function can be passed as an argument to another function

def greet():
     print("Hello students...")

def welcome(fun):
     fun()

welcome(greet)

# A function can be rturned from another function(decorator)

# def outerfun():
#     print("I am in outer block")

#     def innerfun():
#           print("I am in inner block")

#     return innerfun

# return_fun  = outerfun()
# return_fun()


