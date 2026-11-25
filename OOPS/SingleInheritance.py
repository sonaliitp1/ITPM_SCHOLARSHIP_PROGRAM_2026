class Vehical:

    def __init__(self):
        # self.name ="Wagnor"
        # self.price = 245678
        print("Parent class conctructor")

    def message(self):
        print("This is vechicle class")


class Car(Vehical):

    def __init__(self):
        print("Child class constructor")
    
    def show_details(self):
        self.color ="red"
        self.brand="Maruti"

       # print(f"{self.name} {self.price} {self.color} {self.brand} ")


obj = Car()
obj.message()
obj.show_details()




