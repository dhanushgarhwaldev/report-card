import json

data = []
teacherList = ["Rakshak", "Deepak", "Aakash", "Shourya", "Anurag", "David"]


def main():
    userType = verify()
    if userType == "student":
        student = getStudent()
        percentage = findPercentage(student)
        grade = findGrade(percentage)
        finalReport(student, percentage, grade)
    else:
        getTeacher()
        purpose = teacherPurpose()
        if purpose == "add":
            teacherUpdate()
        else:
            student = getStudent()
            percentage = findPercentage(student)
            grade = findGrade(percentage)
            finalReport(student, percentage, grade)


def loadData():
    with open("data.json") as file:
        return json.load(file)


def saveData():
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)


def verify():
    while True:
        userType = input("Student or Teacher (S/T): ").lower().strip()
        match userType:
            case "s" | "student":
                return "student"
            case "t" | "teacher":
                return "teacher"
            case _:
                print("Enter valid identity type.")


def getStudent():
    while True:
        user = input("Who? ").lower().strip()
        for student in data:
            if user == student["name"].lower():
                return student
        print("Enter valid student name.")


def getTeacher():
    while True:
        user = input("Who? ").lower().strip()

        for teacher in teacherList:
            if user == teacher.lower():
                return user
        print("Enter valid teacher name.")


def teacherPurpose():
    while True:
        user = (
            input("Add new student or show existing student report (A/S): ")
            .lower()
            .strip()
        )
        match user:
            case "add" | "a":
                return "add"
            case "show" | "s":
                return "show"
            case _:
                print("Enter valid purpose.")


def teacherUpdate():
    while True:
        userName = input("Student Name: ").strip().title()
        for student in data:
            if student["name"].title() == userName:
                print(
                    f"Student with name '{userName}' already exists, try adding other student."
                )
                break
        else:
            break

    subjects = ["math", "physics", "chemistry", "english", "cs"]
    marks = []

    for subject in subjects:
        while True:
            mark = input(f"Marks scored in {subject}: ")
            if not mark.isdigit() or not 0 <= int(mark) <= 100:
                print("Enter a valid integer between 0 and 100.")
            else:
                marks.append(int(mark))
                break


    newData = {
        "name": userName,
        "math": marks[0],
        "physics": marks[1],
        "chemistry": marks[2],
        "english": marks[3],
        "cs": marks[4],
    }

    data.append(newData)
    saveData()

    print("Student data successfully stored.")


def findPercentage(student):
    subjects = ["math", "physics", "chemistry", "english", "cs"]
    total = sum(student[subject] for subject in subjects)
    return total / len(subjects)

def findGrade(percentage):
    if percentage == 100:
        return "A+ 🏆"
    elif percentage >= 90:
        return "A ⭐"
    elif percentage >= 80:
        return "B 🔥"
    elif percentage >= 70:
        return "C 😟"
    elif percentage >= 60:
        return "D 😐"
    elif percentage >= 50:
        return "E ⚠️"
    else:
        return "Fail 💀"

def finalReport(student, percentage, grade):
    print(f"""
    ========== Report ==========

    Name: {student["name"]}

    Math: {student["math"]}%
    Physics: {student["physics"]}%
    Chemistry: {student["chemistry"]}%
    English: {student["english"]}%
    Cs: {student["cs"]}%

    Percentage: {percentage:.2f}%
    Grade: {grade}

    ============================
    """)


data = loadData()
main()
