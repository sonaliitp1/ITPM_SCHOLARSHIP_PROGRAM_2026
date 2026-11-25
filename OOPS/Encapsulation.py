class Bankaccount:
    # access specifiers -- private,public,protected

    def __init__(self,holder,balance=0):
        self.holder = holder   # public variable
        self._bankname ="HDFC"  # protected variable
        self.__balance = balance # private variable

    def deposit(self,amount):

        if amount <=0:
            print("Deposit Amount must be positive.....")
        else:
            self.__balance += amount
            print(f"Deposited Amount :- {amount} and final Balance :- {self.__balance}")

    def withdrawl(self,amount):

        if amount > self.__balance:
            print("Sorry Insufficient Amount....")
        else:
            self.__balance-=amount 
            print("Withdrwal Amount :- {amount} and Final Balance :- {self.__balance}")

    # def get_balance(self):
    #     print(f"Balance :- {self.__balance}")


acc1 = Bankaccount("Rohan",5000)

acc2 = Bankaccount("Raj",7000)

acc1.deposit(1000)

acc1.withdrawl(10000)

print("__________________________________")

print(acc1._bankname)

print(acc1._Bankaccount__balance)




