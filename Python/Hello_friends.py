print("Enter a string containing digits and special character separated by commas")
string=input("Enter a String")

#1
print(string.split(','),'\n')

#2
nw_str=[]
for i in string.split(','):
    nw_str.append(i[::-1])
print(nw_str,'\n')

#3
def count(i):
    for Y in list(string):
        for J in Y:
            print(J,"has Frequency",string.count(J))

count(string)

#4
def Update(X):
    modify=[]
    for num in string:
        for num1 in num:
            if num1.isalpha:
                modify.append(num1)
            if num1.isdigit():
                if num1=='0':
                    modify.remove(num1)
                    modify.append('a')
                if num1=='1':
                    modify.remove(num1)
                    modify.append('b')
                if num1=='2':
                    modify.remove(num1)
                    modify.append('c')
                if num1=='3':
                    modify.remove(num1)
                    modify.append('d')
                if num1=='4':
                    modify.remove(num1)
                    modify.append('e')
                if num1=='5':
                    modify.remove(num1)
                    modify.append('f')
                if num1=='6':
                    modify.remove(num1)
                    modify.append('g')
                if num1=='7':
                    modify.remove(num1)
                    modify.append('h')
                if num1=='8':
                    modify.remove(num1)
                    modify.append('i')
                if num1=='9':
                    modify.remove(num1)
                    modify.append('j')
            else:
                
                modify.append(num1)
    return modify

Update(string)

#5
L1=str(Update(string))
print(L1.lstrip(),'\n')
print(L1[::-1],'\n')
