# Multiple Instance Methods
# One class can contain multiple instance methods.

# Example: Bank Account
#       4 imp thing's= balance,withdraw,deposit,current Balance

class bankaccount:

    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposited(self,amount):
        self.balance+=amount
        print("Deposited amount:",amount)

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("withdraw amount :",amount)
        else:
            print("Insufficient balance ")

    def show_balance(self) :
        print("Current Balance :",self.balance)

account1=bankaccount("Arjun",5000)

account1.withdraw(1000)
account1.show_balance()
account1.deposited(2000)

account1.show_balance()
# account1.show_balance()



# class student:

#     def __init__(self,roll_number ,name,marks):
#         self.roll_number=roll_number
#         self.name=name
#         self.marks=marks

#     def display(self):
#         return sum(self.marks)/len(self.marks)

    # (or)

class student:
    def __init__(self):
        self.name=input("Enter your name :")
        self.roll_number=int(input('roll_number'))
        self.marks=int(input("enter your marks :"))
    def display(self):
        return self.marks/2


# first_student=student(name="Arjun",marks=[20,40,37],roll_number=20) # if we not miss one of the parameter 
# print(first_student.name)                                            # then it give error of missing one parameter 
# print(first_student.display())

# (or)
a=student()
print(a.display())

b=student()
print(b.display())
