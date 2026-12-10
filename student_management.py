
import sqlite3

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

print("Database connected successfully!")

# Step 2: Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    address TEXT,
    age INTEGER
)
""")

conn.commit()


# Step 3: Add student
def add_student(name, address, age):

    cursor.execute("""
    INSERT INTO students (name, address, age)
    VALUES (?, ?, ?)
    """, (name, address, age))

    conn.commit()
    print("Student added successfully!")


# Step 4: Search student
def search_student(student_id):

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Details")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Address:", student[2])
        print("Age:", student[3])
    else:
        print("Student not found.")


# Step 5: Update student
def update_student(student_id, name, address, age):

    cursor.execute("""
    UPDATE students
    SET name = ?, address = ?, age = ?
    WHERE id = ?
    """, (name, address, age, student_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found.")


# Step 6: Delete student
def delete_student(student_id):

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found.")


# Step 7: Main menu
try:

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter student name: ")
            address = input("Enter address: ")

            try:
                age = int(input("Enter age: "))

                if name.strip() == "":
                    print("Name cannot be empty.")
                elif age <= 0:
                    print("Age must be greater than zero.")
                else:
                    add_student(name, address, age)

            except ValueError:
                print("Please enter a valid age.")

        elif choice == "2":

            try:
                student_id = int(input("Enter student ID: "))
                search_student(student_id)

            except ValueError:
                print("Please enter a valid ID.")

        elif choice == "3":

            try:
                student_id = int(input("Enter student ID: "))

                name = input("Enter new name: ")
                address = input("Enter new address: ")
                age = int(input("Enter new age: "))

                if name.strip() == "" or age <= 0:
                    print("Invalid student details.")
                else:
                    update_student(
                        student_id, name, address, age
                    )

            except ValueError:
                print("Please enter valid details.")

        elif choice == "4":

            try:
                student_id = int(input("Enter student ID: "))
                delete_student(student_id)

            except ValueError:
                print("Please enter a valid ID.")

        elif choice == "5":

            print("Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")

finally:

    conn.close()
    print("Database connection closed.")
