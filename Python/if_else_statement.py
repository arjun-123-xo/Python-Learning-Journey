# Conditional statement 
age=int(input("Enter your age :"))
if(age>=18):                   #      or if age>=18
    print("You are eligible for vote")

else:
    print("You are not eligible for vote")

# Multiple condition of if elif else 

marks = float(input("Enter your marks"))

if marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

#   Question on multiple condition of if else 
# Q. making college admission 

marks1=float(input("Enter your 12th percentage :"))
cet=float(input("Enter your MHT-CET percentile :"))
atten=float(input("Enter your attendance  percentage :"))
income=float(input("Enter your family income :"))
category=str("Enter your category :")

# scholarship eligible
if cet>90:
    print("Your eligible for scholarship ")
else :
    print("Your not eligible for scholarship")

    #  Branch
if cet>=95:
    print("You have three option 1) CSE" \
                                "2) Mechanical" \
                                "3) Civil ")
elif cet >=85 and cet<95 :
    print("You have two option 1) Mechanical" \
                              "2) Civil")
elif  cet >=75 and cet<85 :
    print("You have to select civil brach ")
else :
    print("You don't have any choice of branch") 

