letter =''' Dear <|Name|>
Your are slected
<|Date|>'''

print(letter.replace("<|Name|>","Arjun").replace("<|Date|>","20 Jun"))


# Find the second-largest unique number without using sort() or sorted()

list=[20,60,40,80,10]
largest=float('-inf')
second_large=float('-inf')

for i in list:
    if i >largest:
        second_large=largest
        largest=i
    elif i>second_large and i!=largest:
        second_large=i

print("second_lare :",second_large)


