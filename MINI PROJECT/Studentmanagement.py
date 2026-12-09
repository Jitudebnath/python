print("===================================")
print(" Students Result Management System")
print("===================================")

choice = "Yes"

while choice.lower() == "yes":

    name = input("Enter Student Name:")
    roll_no = int(input("Enter Student Roll_no:"))
    print("Enter valid marks between 0 to 100 ")
    math = int(input("Enter Math marks:"))
    science = int(input("Enter Science marks:"))
    english = int(input("Enter English marks:"))

    total = math + science + english

    percentage = (total/300) * 100

    if percentage >= 90:
        grade = "A+"

    elif percentage >=80:
        grade = "A"

    elif percentage >=70:
        grade = "B"

    elif percentage >=60:
        grade = "B"

    elif percentage >=50:
        grade = "C"

    else:
        grade = "F"

    if percentage >=35:
        result = "Pass"
    else:
        result = " Fail"


    print("\n--------RESULT--------")
    print("Student Name :", name)
    print("Roll Number  :", roll_no)
    print("Total Marks  :", total)
    print(f"Percentage   : {percentage:.2f}")
    print("Grade        :", grade)
    print("Result       :", result)

    choice = input("\n Do you want to add another student( yes/no) ? ")