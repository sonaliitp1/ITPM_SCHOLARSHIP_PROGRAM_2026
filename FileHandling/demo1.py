
try:
    file = open("f1.txt","r")
    content = file.readlines()

    print("File Reading start....")
    print(content)
except FileNotFoundError:
    print("File Not Found...")

finally:
    file.close()
    