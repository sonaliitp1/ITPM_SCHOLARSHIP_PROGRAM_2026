import json
# with open("student.json","r") as fp:
#     # read JSON data
#     data = json.load(fp)

#     #display data
#     print(data)


emp ={
    "empid":101,
    "ename":"john",
    "salary":5600
}

with open("employee.json","w") as fp:
    json.dump(emp,fp,indent=4)
    print("JSON file created")

