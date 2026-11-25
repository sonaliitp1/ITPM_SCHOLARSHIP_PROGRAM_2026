import csv 

# with open("student.csv","r") as fp:
#     data = csv.reader(fp)

#     for row in data:
#         print(row)
    
import pickle 

student ={
    "name":"Abc",
    "age":23,
    "city":"Pune"
}

#save dictionary into file 
with open("student.pkl","wb") as file:
    pickle.dump(student,file)
    print("Data saved successfully")

