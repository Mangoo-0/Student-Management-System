
import sqlite3
import re

from database import connect_db




def is_valid_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None


def get_valid_email():
    while True:
        email = input("Enter email: ").strip()

        if is_valid_email(email):
            return email

        print("Invalid email! Please enter a valid email address.")


def get_valid_age():
    while True:
        age = input("Enter age: ").strip()

        try:
            age = int(age)

            if age <= 0 or age > 120:
                print("Please enter a valid age between 1 and 120.")
                continue

            return age

        except ValueError:
            print("Invalid input! Age must be a number.")




def add_student():
    print("\n--- Add New Student ---")

    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    age = get_valid_age()
    course = input("Enter course: ").strip()
    email = get_valid_email()

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (name, roll_no, age, course, email)
            VALUES (?, ?, ?, ?, ?)
        """, (name, roll_no, age, course, email))

        connection.commit()
        print("\nStudent added successfully!")

    except sqlite3.IntegrityError:
        print("Error: This roll number already exists!")

    finally:
        connection.close()




def view_students():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    if not students:
        print("\nNo students found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:
        print(f"""
ID: {student[0]}
Name: {student[1]}
Roll Number: {student[2]}
Age: {student[3]}
Course: {student[4]}
Email: {student[5]}
--------------------------------------
""")




def update_student():
    print("\n--- Update Student ---")

    roll_no = input("Enter roll number to update: ").strip()

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student is None:
        print("\nStudent not found!")
        connection.close()
        return

    print("\nLeave a field blank to keep its current value.")

    name = input(f"Enter new name [{student[1]}]: ").strip()
    age = input(f"Enter new age [{student[3]}]: ").strip()
    course = input(f"Enter new course [{student[4]}]: ").strip()
    email = input(f"Enter new email [{student[5]}]: ").strip()

    name = name if name else student[1]
    course = course if course else student[4]

    # Validate age if provided
    if age:
        try:
            age = int(age)

            if age <= 0 or age > 120:
                print("Invalid age! Update cancelled.")
                connection.close()
                return

        except ValueError:
            print("Invalid input! Age must be a number.")
            connection.close()
            return

    else:
        age = student[3]

   
    if email:
        if not is_valid_email(email):
            print("Invalid email! Update cancelled.")
            connection.close()
            return
    else:
        email = student[5]

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?, email = ?
        WHERE roll_no = ?
    """, (name, age, course, email, roll_no))

    connection.commit()
    connection.close()

    print("\nStudent updated successfully!")




def delete_student():
    print("\n--- Delete Student ---")

    roll_no = input("Enter roll number to delete: ").strip()

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    if student is None:
        print("\nStudent not found!")
        connection.close()
        return

    print(f"\nStudent Name: {student[1]}")
    print(f"Roll Number: {student[2]}")

    confirm = input(
        "\nAre you sure you want to delete this student? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        cursor.execute(
            "DELETE FROM students WHERE roll_no = ?",
            (roll_no,)
        )

        connection.commit()
        print("\nStudent deleted successfully!")

    else:
        print("\nDeletion cancelled!")

    connection.close()
