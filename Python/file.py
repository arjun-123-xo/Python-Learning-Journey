# Why we use file handling:
# A program can save information even after the program is closed.
#
# Example:
# Player: Arjun
# Score: 950
# Level: 7

# Three main things:
# 1) Read
# 2) Write
# 3) Append


file = open("name.txt", "w")   # open means open file , name.txt = the file which we want to open or edit 
                               # W means  = write function 

file.write("Hello I am Arjun ")  # here we write information inside the file 

file.close()    # helps to close the file


file = open("name.txt", "r")        # r for read and store in content after that we print that

content = file.read()

print(content)

file.close()


# To make changes but in new line use following 
file = open("name.txt", "a")

file.write("\nWelcome to Python")

file.close()