
# Operation 

# open(),read(),


# 1. Opening a file

#   file = open("filename.txt", "mode")

# mode can be =
# "r" = Read file
# "w" = write any thing in a file
# "a" = Append means adding new content without deleting old content.
# "x" =
# "r+" =

####   w  ###

file=open("student.txt","w")
file.write("My name is Arjun")
file.write("\n I am a Coder ")

file.close()

###  r  ###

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


###  a  ###

# How to add content (or) without deleting any line

file=open("student.txt","a")
# add_lines=file.append("\n I am learning Python")
file.write("\nI am learning AI/ML")
add_lines=file.read()
print(add_lines)

file.close()


###  x ###


