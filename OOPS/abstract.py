x =10 

y = 10

print(hex(id(x)))
print(hex(id(y)))


num1 = 100                               stack                           heap
num2 = 200 
def fun(num1,num2):                      num1,num2,fun(),result            100
    return num1+num2                                                       200

                                                                           300
result = fun(num1,num2)

print(result)
