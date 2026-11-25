print("Welcome to Exception Handling....")

try:
    a = int(input("Enter First number"))
    b = int(input("Enter Second number"))
    list1 =[23,34,45,56]
    print(list1[4])
    c = a/b  
    print(c)
except ZeroDivisionError as e:
    print("Cannot Divide by 0")
except ValueError:
    print("Invalid Input...")
except IndexError:
    print("List index is out of range")

print("Program continue.. ")


