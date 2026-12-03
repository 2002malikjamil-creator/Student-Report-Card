SUBJECTS = ("English", "Maths", "Computer")

# Step 1: get_marks(subject)

def get_marks(subject):
    while True:
        marks = input(subject +  "marks: ")
        if marks.isdigit() and 0 <= int(marks) <= 100:
            return int(marks)
        else:
            print("Invalid marks, try again")   

# Step 2: calculate_result(marks) 

def calculate_result(marks):
    total = sum(marks)
    percentage = round(total / 300 * 100, 2)

    if percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    return total, percentage, grade

# 3. Print student report card
def print_report(name, marks):
    total, percentage, grade = calculate_result(marks)

    print("\n------ Report Card ------")
    print("Name:", name)

    for i in range(len(SUBJECTS)):
        print(SUBJECTS[i], "   ", marks[i])

    if grade == "F":
        result = "Fail"
    else:
        result = "Pass"

    print("Total:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade, " Result:", result)

# 4. Find class topper
def find_topper(students):
    topper_name = ""
    highest_percentage = 0

    for name, marks in students:
        total, percentage, grade = calculate_result(marks)

        if percentage > highest_percentage:
            highest_percentage = percentage
            topper_name = name

    return topper_name, highest_percentage

# Main Program

students = []

n = int(input("How many students? "))

for i in range(n):
    name = input("\nStudent " + str(i + 1) + " name: ").title()

    marks = ()

    for subject in SUBJECTS:
        marks = marks + (get_marks(subject),)

    students.append((name, marks))

# Print all report cards
for name, marks in students:
    print_report(name, marks)

# Find topper and class average
topper_name, topper_percentage = find_topper(students)

total_percentage = 0

for name, marks in students:
    total, percentage, grade = calculate_result(marks)
    total_percentage += percentage

average = round(total_percentage / n, 2)

print("\nTopper:", topper_name, "(", topper_percentage, "%)")
print("Class average:", average, "%")