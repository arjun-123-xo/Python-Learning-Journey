'''
Q.1 Create one string from user store in one variable , saperated by space and conver that words 
into list after 
'''

Text=input("Enter text :")
saperate =Text.split(" ")
print(saperate)
store=list(saperate)
print(store)
print(list(Text))

'''
create one list and remove all duplicate values without using set()'''

list=[2,4,3,2,4,7]
unique_num=[]
for i in list:
    if i not in unique_num:
        unique_num.append(i)

print("Orignal list :",list)
print("Final list after removing duplicates :",unique_num)

print("Here I am , Can You find Me")
