import pickle 

with open("student.pkl","rb") as file:
    #load stored data
    data = pickle.load(file)

    print(data)

    print("Name :-",data["name"])
    print("Age :- ",data["age"])
    print("City :-",data["city"])


# list=["A","B","C","D"] --- names.pkl 

# enter name -- E

# name,age,city-- student.txt 

name = input("Enter name")
age = input("Enter age")
city = input("Enter city")

with open("info.txt","a") as fp:
    fp.write("\n"+name+"\t")
    fp.write(age+"\t")
    fp.write(city+"\t")



name ="ABC"
age=23
city="Pune"

with open("info1.pkl","wb") as file:
    pickle.dump(name,file)
    pickle.dump(age,file)
    pickle.dump(city,file)

with open("info1.pkl","wb") as file:
    n = pickle.load(name,file)
    a = pickle.load(age,file)
    c= pickle.load(city,file)
    print(n,a,c)



