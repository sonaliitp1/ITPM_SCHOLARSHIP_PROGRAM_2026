# Check whether a person is eligible for voting or not

# try:
#     age = int(input("Enter age"))

#     if age < 18:
#         raise ValueError("Not Eligible to voting....")
#     print("Eligible to vote")
# except ValueError as e:
#     print(e)


# Creating Custom Exception 

class NotEligible(Exception):
    pass

try:
    age = int(input("Enter age"))

    if age < 18:
        raise NotEligible("Not Eligible to voting....")
    
    print("Eligible to vote")
    
except ValueError as e:
    print(e)





