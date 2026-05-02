# ============================================================
#  Student Record Manager
#  CSF101 - Programming Methodology
# ============================================================

students = []   # List to store all student records


# ──────────────────────────────────────────────
# 1. displayMenu
# ──────────────────────────────────────────────
def displayMenu():
    print("\n----- Student Record Manager -----")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student by ID")
    print("4. Show Statistics")
    print("5. Save to File")
    print("6. Load from File")
    print("7. Exit")
    print("----------------------------------")


# ──────────────────────────────────────────────
# 2. addStudent
# ──────────────────────────────────────────────
def addStudent():
    print("\n--- Add Student ---")

    # Student ID
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    for s in students:
        if s["id"].upper() == student_id.upper():
            print(f"Error: Student ID '{student_id}' already exists.")
            return

    # Name
    name = input("Enter Name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    # Age
    age_input = input("Enter Age: ").strip()
    if not age_input.isdigit():
        print("Error: Age must be a whole number.")
        return
    age = int(age_input)
    if age < 5 or age > 99:
        print("Error: Age must be between 5 and 99.")
        return

    # Marks
    marks_input = input("Enter Marks: ").strip()
    try:
        marks = float(marks_input)
    except ValueError:
        print("Error: Marks must be a number.")
        return
    if marks < 0 or marks > 100:
        print("Error: Marks must be between 0 and 100.")
        return

    # Grade
    grade = getGrade(marks)

    # Save record
    students.append({
        "id":    student_id,
        "name":  name,
        "age":   age,
        "marks": marks,
        "grade": grade
    })

    print("Student added successfully.")


# ──────────────────────────────────────────────
# Helper: compute letter grade
# ──────────────────────────────────────────────
def getGrade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


# ──────────────────────────────────────────────
# 3. displayStudents
# ──────────────────────────────────────────────
def displayStudents():
    print("\n--- All Student Records ---")

    if not students:
        print("No student records found.")
        return

    print(f"\n{'ID':<10} {'Name':<20} {'Age':<6} {'Marks':<8} {'Grade'}")
    print("-" * 50)

    for s in students:
        print(f"{s['id']:<10} {s['name']:<20} {s['age']:<6} {s['marks']:<8.1f} {s['grade']}")

    print("-" * 50)
    print(f"Total records: {len(students)}")


# ──────────────────────────────────────────────
# 4. searchStudent
# ──────────────────────────────────────────────
def searchStudent():
    print("\n--- Search Student ---")
    search_id = input("Enter Student ID: ").strip()

    for s in students:
        if s["id"].upper() == search_id.upper():
            print("\nStudent found:")
            print("-" * 30)
            print(f"  Student ID : {s['id']}")
            print(f"  Name       : {s['name']}")
            print(f"  Age        : {s['age']}")
            print(f"  Marks      : {s['marks']:.1f}")
            print(f"  Grade      : {s['grade']}")
            print("-" * 30)
            return

    print(f"Student with ID '{search_id}' not found.")


# ──────────────────────────────────────────────
# 5. calculateStatistics
# ──────────────────────────────────────────────
def calculateStatistics():
    print("\n--- Statistics ---")

    if not students:
        print("No records available to compute statistics.")
        return

    marks_list = [s["marks"] for s in students]

    highest = max(marks_list)
    lowest  = min(marks_list)
    average = sum(marks_list) / len(marks_list)

    top_student = next(s for s in students if s["marks"] == highest)
    bot_student = next(s for s in students if s["marks"] == lowest)
    passed      = sum(1 for m in marks_list if m >= 50)

    print("-" * 35)
    print(f"  Total Students : {len(students)}")
    print(f"  Highest Marks  : {highest:.1f}  ({top_student['name']})")
    print(f"  Lowest Marks   : {lowest:.1f}  ({bot_student['name']})")
    print(f"  Average Marks  : {average:.2f}")
    print(f"  Pass Rate      : {passed}/{len(students)} "
          f"({passed/len(students)*100:.1f}%)")
    print("-" * 35)


# ──────────────────────────────────────────────
# 6. saveToFile
# ──────────────────────────────────────────────
def saveToFile():
    if not students:
        print("No records to save.")
        return

    filename = "student_records.txt"

    with open(filename, "w") as f:
        f.write("STUDENT RECORDS\n")
        f.write("=" * 40 + "\n\n")

        for s in students:
            f.write(f"ID: {s['id']}\n")
            f.write(f"Name: {s['name']}\n")
            f.write(f"Age: {s['age']}\n")
            f.write(f"Marks: {s['marks']}\n")
            f.write(f"Grade: {s['grade']}\n")
            f.write("---\n")

        marks_list = [s["marks"] for s in students]
        f.write("\nSTATISTICS\n")
        f.write(f"Total: {len(students)}\n")
        f.write(f"Highest: {max(marks_list):.1f}\n")
        f.write(f"Lowest: {min(marks_list):.1f}\n")
        f.write(f"Average: {sum(marks_list)/len(marks_list):.2f}\n")

    print(f"Records saved to '{filename}' successfully.")


# ──────────────────────────────────────────────
# 7. loadFromFile
# ──────────────────────────────────────────────
def loadFromFile():
    filename = input("Enter filename to load (e.g. student_records.txt): ").strip()

    try:
        with open(filename, "r") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return

    blocks  = content.split("---")
    loaded  = 0
    skipped = 0

    for block in blocks:
        lines = block.strip().splitlines()
        record = {}
        for line in lines:
            if ": " in line:
                key, _, value = line.partition(": ")
                record[key.strip()] = value.strip()

        if all(k in record for k in ("ID", "Name", "Age", "Marks")):
            # Skip duplicates
            if any(s["id"] == record["ID"] for s in students):
                skipped += 1
                continue
            try:
                students.append({
                    "id":    record["ID"],
                    "name":  record["Name"],
                    "age":   int(record["Age"]),
                    "marks": float(record["Marks"]),
                    "grade": getGrade(float(record["Marks"]))
                })
                loaded += 1
            except ValueError:
                pass   # skip malformed records

    print(f"Loaded {loaded} record(s).", end="")
    if skipped:
        print(f" {skipped} duplicate(s) skipped.", end="")
    print()


# ──────────────────────────────────────────────
# Main program loop
# ──────────────────────────────────────────────
def main():
    print("Welcome to the Student Record Manager!")

    while True:
        displayMenu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            addStudent()
        elif choice == "2":
            displayStudents()
        elif choice == "3":
            searchStudent()
        elif choice == "4":
            calculateStatistics()
        elif choice == "5":
            saveToFile()
        elif choice == "6":
            loadFromFile()
        elif choice == "7":
            print("\nGoodbye! Program terminated.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


# ──────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────
if __name__ == "__main__":
    main()