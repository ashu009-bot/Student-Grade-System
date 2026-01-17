student_data = []

while True:

    print("\n----Welcome to the student grade managment system----")
    print(" ")
    print("1 : Add student (ask for name , roll number , and grade)")
    print("2 : view all student ")
    print("3 : find top student")
    print("4 : Exit")
    print("5 : delete  the student data")

    choice = input("Enter the number for different query::-")

    if choice == "1":

        name = input("Enter the name of the student:::---")
        roll_no = int(input("Enter the roll number :::---"))
        grade = input("Enter the grade(A , B , C , D):::---").lower()

        class_student_data = {"name" : name , "roll_number" :roll_no , "grade" : grade }
        student_data.append(class_student_data)
        print(f" name : {name} , Roll number : {roll_no} , grade : {grade} ")
        print(f"New student named {name} is added in stdent database ------")


    elif choice == "2":
        for student in student_data:
            print(f"name : {student['name']} , Roll number : {student['roll_number']} , Grade : {student['grade']}")

    elif choice == "3":
        topper_found = False
        for student in student_data:
            if student["grade"] == "a":
                print(f"----the topper of the class is {student['name']}...")
                topper_found = True

        # MOVE THIS TO THE LEFT (Align with 'for')
        if not topper_found:
            print("No student got grade A in the class.")

    elif choice == "4":
        print("thanks for using student data base managment system ---- good bye ---")
        break

    elif choice == "5":
        roll_no_to_remove = int(input("Enter the roll number to remove the student from the data base :::---")) 
        roll_number_found = False
        for student in student_data:
            if student["roll_number"] == roll_no_to_remove:
                student_data.remove(student)
                print(f"Student with roll number {roll_no_to_remove} has been removed.")
                roll_number_found = True
        if not roll_number_found:
            print("No student with this roll number")
            


 



    