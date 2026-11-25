class HDFCSavingAccount():

    def roi(self,bal):
        self.balance= bal
        return self.balance * 2.5

    def account_details(self):
        print(f"Bank Name :-HDFC \t  Rate of Intrest:-{self.roi(56000)}\t Initial Balance :- {self.balance}")


class ICICISavingAccount():
    def roi(self,bal):
            self.balance= bal
            return self.balance * 3.5
    
    def account_details(self):
           print(f"Bank Name :-ICICI \t  Rate of Intrest:-{self.roi(78000)}\t Initial Balance :- {self.balance}")
   

class Customer(HDFCSavingAccount,ICICISavingAccount):
     
    def __init__(self,name):
         self.name = name

    def customer_details(self):
         print(f"{self.name}\t")
         self.account_details()
         self.account_details() 

c1 = Customer("Karan")
c1.customer_details()

         
    



