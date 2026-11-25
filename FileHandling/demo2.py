# try:
#     file = open("f2.txt","a")
#     lines =[
#         "Fast Api is a python rest framework\n"
#         "Learning Django\n"
#         "Deep Learning is subset of AI"
#     ]
#     file.writelines(lines)
#     print("Content Added....")

# except FileNotFoundError:
#     print("File Not Found")
# finally:
#     file.close()

# using with statement 

# with open("f2.txt","r") as fp:
#     # content = fp.read()
#     print(fp.tell())
#     print(fp.read(5))
#     print(fp.tell())


with open("f2.txt","r") as fp:
    fp.seek(5)
    content = fp.read()
    print(content)

import os

if os.path.exists("f1.txt"):
    os.remove("f1.txt")
    print("file deleted")
else:
    print("File not exists")




   

