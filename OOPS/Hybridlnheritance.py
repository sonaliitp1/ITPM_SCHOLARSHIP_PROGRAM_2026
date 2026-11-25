class BankAccount():
    def account_details(self):
        print("Bank Account Details")

class SavingAccount(BankAccount):
    def account_details(self):
        print("Saving Account Details")
        super().account_details()

class CurrentAccount(BankAccount):
    def account_details(self):
        print("Current Account Details")
        super().account_details()


class PremiumAccount(SavingAccount,CurrentAccount):
    def account_details(self):
        print("Premium Account Details")
        super().account_details()


obj = PremiumAccount()
obj.account_details()



