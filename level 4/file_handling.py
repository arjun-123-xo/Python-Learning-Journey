
# Operation 

# .open(),.read(),.write()


# 1. Opening a file

#   file = open("filename.txt", "mode")

# mode can be =
# "r" = Read file
# "w" = write any things in a file
# "a" = Append means adding new content without deleting old content.
# "x" = Create a new file (error if it exists)
# "r+" = Read and write

####   w  ###

file=open("student.txt","w")
file.write("My name is Arjun")
file.write("\n I am a Coder ")

file.close()

text=open("student.txt","w")

text.write("Hii I am again")

text.close



##  r  ###

# 1)
file=open("student.txt","r")
data=file.read()
print(data)
file.close()


#  2) readline()  =  Reads one line.

file=open("student.txt","r")
first=file.readline()
print(first)
file.close()



# 3)readlines()   =  Reads all lines and returns a list.

file=open("student.txt","r")
first=file.readlines()
print(first)
file.close()


'''
Access individual lines
Because readlines() returns a list, you can access elements using indexing.
'''
file = open("student.txt", "r")

data = file.readlines()

print(data[0])
print(data[1])
print(data[2])

file.close()


'''
But with with open(), Python automatically closes the file when the block finishes
'''

with open("student","r") as pop:
    data=pop.read()
    print(data)

# "Here I not write { pop.close() }"
# "You don't need to write pop.close() manually."




###  a  ###

# How to add content (or) without deleting any line

file=open("student.txt","a")
# add_lines=file.append("\n I am learning Python")
file.write("\nI am learning AI/ML")
add_lines=file.read()
print(add_lines)

file.close()


###  x ###


