# # # 1. Public Variables
# # # Public variables can be accessed from inside and outside the class.

# # class Student:
# #     def __init__(self,name):
# #         self.name=name
# #         print(self.name)
# # s1=Student("Arjun")

# # print(s1.name)

# # 2. Protected Variables
# # Protected variables are written with a single underscore _

# class Student():
#     def __init__(self,name):
#         self._name=name
# s1=Student("Arjun")

# # print(s1.name)      # It shows Error

# print(s1._name)        # It prints name

# # 3. Private Variables
# # Private variables are written with double underscores __

# class Student:
#     def __init__(self,name):
#         self.__name=name

# s1=Student("Pradip")
# # # print(s1.__name)     # Shows error because Name "Mangling"   to access we use _Student__name

# # print(s1.__Student__name) # Not work

# # How to Access Private Variables?

# class Student:

#     def __init__(self, name):
#         self.__name = name

#     def get_name(self):
#         return self.__name


# s1 = Student("Pradip")

# print(s1.get_name())


'''
Getter and Setter Methods
These are very important in Encapsulation.

Getter: Used to retrieve private data.

Setter: Used to modify private data with validation.

Example: Bank Account'''


class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    # Getter
    def Check_balance(self):
        return self.__balance

    # Setter
    def New_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
            print("Balance Updated Successfully")
        else:
            print("Invalid Amount")


s1 = BankAccount(1000)

print("Old Balance:", s1.Check_balance())

s1.New_balance(3000)

print("New Balance:", s1.Check_balance())

s2=BankAccount(-300)
s2.New_balance(-500)   # It shows Invalid amount
print("New Balance:", s1.Check_balance())



'''
Understand the difference
Method	    Purpose

1.Getter	1.Reads private data
2.Setter	2.Updates private data'''

# Hindi: Getter ka kaam data ko read karna hai, aur Setter ka kaam data ko update karna hai.


