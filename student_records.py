def add_student():
    name = input("Enter the name of the student: ").strip()
    roll_no = input("Enter the roll number of the student: ").strip()
    marks1 = input("Enter the marks of the student: ").strip()
    marks2 = input("Enter the marks of the student: ").strip()
    marks3 = input("Enter the marks of the student: ").strip()
    marks = [marks1, marks2, marks3]
    student_data = []
    if roll_no.isdigit() and all(m.isdigit() for m in marks):
        try:
            if len(roll_no) != 3 or any(len(m) > 3 for m in marks):
                print("Roll number must be 3 digits and marks must be less than or equal to 3 digits.")
            else:
                student_data.append({"name": name, "marks": [int(m) for m in marks], "roll_no": int(roll_no)})
                print("Student data:", student_data)
        except ValueError:
            print("Invalid input. Please enter valid numbers for roll number and marks.")
    else:
        print("Invalid input. Roll number and marks must be numeric.")
    return student_data

def save_student_data():
    with open("students.txt", "a+") as file:
        student_data = add_student()
        if student_data:
            file.write(str(student_data) + "\n")
            print("Student data saved to students.txt.")
    return student_data

def search_student():
    search_roll_no = input("Enter the roll number of the student to search: ").strip()
    if not search_roll_no.isdigit():
        print("Invalid input. Roll number must be numeric.")
        return
    try:
        with open("students.txt", "r") as file:
            students = file.readlines()
            for student in students:
                if f"'roll_no': {int(search_roll_no)}" in student:
                    print("Student found:", student)
                    return
            print("Student not found.")
    except FileNotFoundError:
        print("No student records found. The students.txt file does not exist.")

def highest_average():
    try:
        with open("students.txt", "r") as file:
            students = file.readlines()
            averages = []
            for student in students:
                if "'marks':" in student:
                    marks_str = student.split("'marks': [")[1].split("]")[0]
                    marks = [int(m) for m in marks_str.split(", ")]
                    averages.append(sum(marks) / len(marks))
            if averages:
                print("Highest average:", max(averages))
            else:
                print("No student records found.")
    except FileNotFoundError:
        print("No student records found. The students.txt file does not exist.")
    return max(averages) if averages else None

while True:
    action = input("Choose an action: add, search, highest_average, or exit: ").strip().lower()
    if action == "add":
        save_student_data()
    elif action == "search":
        search_student()
    elif action == "highest_average":
        highest_average()
    elif action == "exit":
        print("Exiting the program.")
        break
    else:
        print("Invalid action. Please enter add, search, highest_average, or exit")
