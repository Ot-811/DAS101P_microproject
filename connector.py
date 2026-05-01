import mysql.connector
from datetime import datetime

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="22222222",
        database="hotel_shift_management"
    )

def add_employee(conn):
    cursor = conn.cursor()
    emp_id = int(input("Employee ID: "))
    name = input("Name: ")
    phone = input("Phone: ")

    query = "INSERT INTO Employee VALUES (%s, %s, %s)"
    cursor.execute(query, (emp_id, name, phone))
    conn.commit()
    print("Employee added")

def add_shift(conn):
    cursor = conn.cursor()
    shift_id = int(input("Shift ID: "))
    date = input("Date (YYYY-MM-DD): ")
    start = input("Start Time (HH:MM:SS): ")
    end = input("End Time (HH:MM:SS): ")

    query = "INSERT INTO Shift VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (shift_id, date, start, end))
    conn.commit()
    print("Shift added")

def assign_shift(conn):
    cursor = conn.cursor()
    emp_id = int(input("Employee ID: "))
    shift_id = int(input("Shift ID: "))

    query = "INSERT INTO Assignment VALUES (%s, %s)"
    cursor.execute(query, (emp_id, shift_id))
    conn.commit()
    print("Shift assigned")

def mark_attendance(conn):
    cursor = conn.cursor()
    emp_id = int(input("Employee ID: "))
    shift_id = int(input("Shift ID: "))
    status = input("Status (Present/Absent/Late): ")
    check_in = input("Check-in time (HH:MM:SS): ")
    check_out = input("Check-out time (HH:MM:SS): ")

    query = """
    INSERT INTO Attendance (employee_id, shift_id, status, check_in_time, check_out_time)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (emp_id, shift_id, status, check_in, check_out))
    conn.commit()
    print("Attendance marked")

def view_attendance(conn):
    cursor = conn.cursor()
    query = """
    SELECT e.name, a.shift_id, a.status
    FROM Attendance a
    JOIN Employee e ON e.employee_id = a.employee_id
    """
    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

def update_employee(conn):
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to update: "))
    name = input("New Name: ")
    phone = input("New Phone: ")

    query = """
    UPDATE Employee
    SET name = %s, phone = %s
    WHERE employee_id = %s
    """

    try:
        cursor.execute(query, (name, phone, emp_id))
        conn.commit()
        print("Employee updated")
    except Exception as e:
        conn.rollback()
        print("Error:", e)

def delete_employee(conn):
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to delete: "))

    query = "DELETE FROM Employee WHERE employee_id = %s"

    try:
        cursor.execute(query, (emp_id,))
        conn.commit()
        print("Employee deleted")
    except Exception as e:
        conn.rollback()
        print("Error:", e)

def update_attendance(conn):
    cursor = conn.cursor()
    emp_id = int(input("Employee ID: "))
    shift_id = int(input("Shift ID: "))
    status = input("New Status (Present/Absent/Late): ")

    query = """
    UPDATE Attendance
    SET status = %s
    WHERE employee_id = %s AND shift_id = %s
    """

    try:
        cursor.execute(query, (status, emp_id, shift_id))
        conn.commit()
        print("Attendance updated")
    except Exception as e:
        conn.rollback()
        print("Error:", e)

def menu():
    print("\n--- Employee Shift Management ---")
    print("1. Add Employee")
    print("2. Add Shift")
    print("3. Assign Shift")
    print("4. Mark Attendance")
    print("5. View Attendance")
    print("6. Update Employee")
    print("7. Delete Employee")
    print("8. Update Attendance")
    print("9. Exit")

def main():
    conn = connect()

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            add_employee(conn)
        elif choice == "2":
            add_shift(conn)
        elif choice == "3":
            assign_shift(conn)
        elif choice == "4":
            mark_attendance(conn)
        elif choice == "5":
            view_attendance(conn)
        elif choice == "6":
            update_employee(conn)
        elif choice == "7":
            delete_employee(conn)
        elif choice == "8":
            update_attendance(conn)
        elif choice == "9":
            conn.close()
            print("Exiting...")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()