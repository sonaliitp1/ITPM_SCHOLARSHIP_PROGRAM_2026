class UPI:
    def payment(self,amount):
        print(f"Paid Rs. {amount} using UPI")


class CreditCard:
     def payment(self,amount):
        print(f"Paid Rs. {amount} using Credit Card")

class Cash:
    def payment(self,amount):
        print(f"Paid Rs. {amount} using Cash")

    # def checkout(payment_method,amount):
    #     payment_method.payment(amount)


    
for obj in (UPI(),CreditCard(),Cash()):
    obj.payment(56000)



























