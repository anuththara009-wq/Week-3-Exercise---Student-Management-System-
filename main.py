import sqlite3

# SQLite database connection
conn = sqlite3.connect("students.db")

# Create cursor
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    address TEXT NOT NULL,
    age INTEGER NOT NULL
)
""")

# Save changes
conn.commit()

print("Database connected successfully!")

def add_student():
    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    cursor.execute("""
    INSERT INTO students (name, address, age)
    VALUES (?, ?, ?)
    """, (name, address, age))

    conn.commit()

    print("Student added successfully!")
    
#Update student information    
def update_student():
    student_id = int(input("Enter student ID: "))

    new_address = input("Enter new address: ")
    new_age = int(input("Enter new age: "))

    cursor.execute("""
    UPDATE students
    SET address = ?, age = ?
    WHERE student_id = ?
    """, (new_address, new_age, student_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student ID not found!")
        
        
#Delete student information
def delete_student():
    student_id = int(input("Enter student ID: "))

    cursor.execute("""
    DELETE FROM students
    WHERE student_id = ?
    """, (student_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student ID not found!")
        
# Query student information
def query_student():
    name = input("Enter student name to search: ")
    cursor.execute("""
    SELECT * FROM students
    WHERE name LIKE ?
    """, ('%' + name + '%',))

    records = cursor.fetchall()

    if records:
        print("\nStudent Information")
        print("-------------------------")

        for student in records:
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Address:", student[2])
            print("Age:", student[3])
            print("-------------------------")
    else:
        print("No student found!")


def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        print("\nStudent Information")
        print("-------------------------")

        for student in records:
            print("Student ID:", student[0])
            print("Name:", student[1])
            print("Address:", student[2])
            print("Age:", student[3])
            print("-------------------------")
    else:
        print("No students found!")


def main_menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add New Student")
        print("2. Update Student Information")
        print("3. Delete Student")
        print("4. Search Student Information")
        print("5. View All Students")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            update_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            query_student()
        elif choice == "5":
            view_students()
        elif choice == "6":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice! Please try again.")


try:
    main_menu()
finally:
    conn.close()
    print("Database connection closed.")

        