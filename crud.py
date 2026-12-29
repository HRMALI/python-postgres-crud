
import psycopg

# Connect to PostgreSQL
conn = psycopg.connect(
    dbname="python_crud_db",
    user="malihiteshrameshkumar"
)

print("PostgreSQL connected successfully!")

# Add Student
def add_student():
    name = input("Enter name: ")
    email = input("Enter email: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")

    with conn.cursor() as cur:
        cur.execute(
            """INSERT INTO students (name, email, age, course)
               VALUES (%s, %s, %s, %s)
               RETURNING id""",
            (name, email, age, course)
        )
        student_id = cur.fetchone()[0]

    conn.commit()
    print("Student added successfully! ID:", student_id)


# View Students
def view_students():
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students")
            records = cur.fetchall()

        print("\n--- Student Records ---")

        if records:
            for student in records:
                print(student)
        else:
            print("No student records found!")

    except Exception as e:
        print("Error displaying students:", e)


def update_student():
    try:
        student_id = int(input("Enter student ID: "))

        name = input("Enter new name: ")
        email = input("Enter new email: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")

        with conn.cursor() as cur:
            cur.execute(
                """UPDATE students
                   SET name=%s, email=%s, age=%s, course=%s
                   WHERE id=%s""",
                (name, email, age, course, student_id)
            )

            updated = cur.rowcount

        conn.commit()

        if updated:
            print("Student updated successfully!")
        else:
            print("Student ID not found.")

    except ValueError:
        print("Invalid input! Please enter a numeric ID and age.")


# Delete Student
def delete_student():
    student_id = int(input("Enter student ID: "))

    with conn.cursor() as cur:
        cur.execute(
            "DELETE FROM students WHERE id=%s",
            (student_id,)
        )
        deleted = cur.rowcount

    conn.commit()

    if deleted:
        print("Student deleted successfully!")
    else:
        print("Student ID not found.")


# Main Menu
try:
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Application closed.")
            break
        else:
            print("Invalid choice! Try again.")

finally:
    conn.close()
    print("Database connection closed.")
