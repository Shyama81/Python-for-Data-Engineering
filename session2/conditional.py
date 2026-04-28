marks = int (input("Input your marks:"))

if marks >=80:
    print("Grade: A")
elif marks<80 and marks >=50:
    print("Grade: B") 
else:
    print("Fail")    

print("--------"*9)

age = int(input("Enter your age:"))
criminal_record = input("Do you have any criminal records:")    
if age>=18 and criminal_record == "no":
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")


