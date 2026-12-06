# list in python  written in      []     // in c or c++ we use array for store same data type 
# properties of list

#  1) Ordered → Items maintain their order.       :  a = [10, 20, 30]

#  2) Mutable → You can change items after creating the list.  ":  a[0] = 100

#  3) Allows duplicates → Same value can appear multiple times.   :  a = [10, 20, 10, 30]

#  4)  an store different data types → A list can contain integers, strings, floats, etc.   : a = [10, "Hello", 3.14, True]

# 5) Indexed → Each item has an index starting from 0.   : a = [10, 20, 30]
#                                                               0   1   2

#  6) a = [10, 20, 30]  so the last element :  print(a[-1])   # 30
# 
#  7)  Dynamic size → You can add or remove items.
#            a.append(40)
#           a.remove(20)

# example  
fruit =["Apple","Banana","Mango","orange"]

# To access any fruit in list 
print(fruit[2])

fruit.remove("Apple")  # remove any element 
fruit.append("AAAA")     # add any element 

#  Replace any element 
fruit[2]="SSSSS"

print(fruit)

# find the length of any list 
print(len(fruit))

# reverse() any list 
numbers = [10, 20, 30, 40]

numbers.reverse()

print(numbers)

# Out put   : [40, 30, 20, 10]

#  sorting by using 
numbers = [40, 10, 30, 20]

numbers.sort()

print(numbers)
# out put : [10,20,30,40]


#  pop("enter index which you want ") → Remove item by index
fruits = ["apple", "banana", "mango"]
fruits.pop(1)
print(fruits)

# out put  :  ['apple', 'mango']

# insert() → Add at a specific position
fruits = ["apple", "mango"]

fruits.insert(1, "banana")

print(fruits)

# out put : ['apple', 'banana', 'mango']

