try:
    num = [12,34,45,67,78]
    a = input("enter value")
    print(int(a))

    result = num[0]+num[5]
    print(result)

    c = num[0]/num[5]
    print(c)


except ZeroDivisionError as e:
    print(e)
except IndexError as e :
    print(e)
except Exception as e :
    print("An error occured...",e)




