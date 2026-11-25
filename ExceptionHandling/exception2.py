print("Welcome to Exception Handling....")

try:
    a = int(input("Enter First number"))
    b = int(input("Enter Second number"))
    list1 =[23,34,45,56]
    global c 
    c = a/b  
    print(list1[4])
  
except (ZeroDivisionError,ValueError,IndexError) as e:
    print("Exception Occured :-",e)

   
finally:
   
    print("Program continue..")

print(c)




