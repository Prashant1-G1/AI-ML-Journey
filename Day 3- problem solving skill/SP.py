Students={}

def add_student():
    roll=int(input("Enter roll Number: "))
    if roll in Students:
        print("Roll number Already exist!")
    else:
        name=input("Enter Name: ").capitalize()
        Students[roll]={"Name":name, "Marks":{}}

def add_marks():
    roll=int(input("Enter roll number: "))
    is_running=True
    while is_running:
        if roll in Students:
            subject=input("Enter subject number: ")
            marks=int(input("Enter obtained marks: "))
            Students[roll]["Marks"][subject]=marks
        i=input("Continue?=")
        if i!="y":
            is_running=False

def view_Student():
    roll=int(input("Enter roll number: "))
    if roll in Students:
        print(f"Student Name: {Students[roll]["Name"]}")
        print("Marks Obtained:")
        for subject, mark in Students[roll]["Marks"].items():
            print(f"{subject} : {mark} \n")

def view_all_student():
    for i in Students:
        print(f"Student Name: {Students[i]["Name"]}")
        print("Marks Obtained")
        for subject, mark in Students[i]["Marks"].items():
            print(f"{subject}: {mark}")
        print()

def main():
    while True:
        print("\n1. Add Students")
        print("2. Add Marks")
        print("3. View Student")
        print("4. View all Students")
        print("5. Exit")

        option = int(input("Select: "))

        match option:
            case 1:
                add_student()

            case 2:
                add_marks()

            case 3:
                view_Student()

            case 4:
                view_all_student()

            case 5:
                print("Goodbye!")
                break

            case _:
                print("Invalid option")


main()

            
    