class Account():
    def __init__(self,balance):
        self.balance = balance 
    def calculate_roi(self):
        pass

class SavingAccount(Account):

    def calculate_roi(self):
        return self.balance * 0.04

class SeniorCitizen(Account):

    def calculate_roi(self):
        return self.balance * 0.05 


for acc in (SavingAccount(45000),SeniorCitizen(56999)):
    print(acc.calculate_roi())
  




        