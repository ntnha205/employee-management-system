import csv
import os
from config import FILE_NAME, FIELD_NAMES
from config import DEPARTMENTS
from employee_validation import (
    get_validated_input,
    validate_full_name,
    validate_phone,
    validate_email,
    validate_date,
    validate_department,
    validate_job_title,
    display_departments
)

def initialize_csv():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME)==0:
        with open (FILE_NAME, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
            writer.writeheader()


def load_employees():
    employees = []
    with open(FILE_NAME, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            employees.append(row)
    return employees


def save_employees(employees):
    with open(FILE_NAME, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)
        writer.writeheader()
        writer.writerows(employees)


def search_employees(employees, keyword):
    results = []
    for employee in employees:
        if keyword.lower() in employee['full_name'].lower():
            results.append(employee)
    return results


def display_employee(employee):
    print("\n========== EMPLOYEE INFORMATION ==========")
    print(f"Full name: {employee['full_name']}")
    print(f"Phone: {employee['phone']}")
    print(f"Email: {employee['email']}")
    print(f"Date of birth: {employee['date_of_birth']}")
    print(f"Department: {employee['department']}")
    print(f"Job title: {employee['job_title']}")
    print(f"Join date: {employee['join_date']}")
    print("==========================================")


def display_search_results(results):
    if not results:
        print("No employees found.")
    else:
        print(f"\nFound {len(results)} employees:")
        for employee in results:
            display_employee(employee)


def get_employee_input(employees):
    print("\n========== ADD NEW EMPLOYEE ==========")

    full_name = get_validated_input(
        "full name", employees, validate_full_name
    )
    if full_name is None:
        return None

    phone = get_validated_input(
        "phone", employees, validate_phone
    )
    if phone is None:
        return None

    email = get_validated_input(
        "email", employees, validate_email
    )
    if email is None:
        return None

    date_of_birth = get_validated_input(
        "date of birth (YYYYMMDD)", employees, validate_date
    )
    if date_of_birth is None:
        return None

    display_departments()
    department_choice = get_validated_input(
        "department number", employees, validate_department
    )
    if department_choice is None:
        return None

    department = DEPARTMENTS[int(department_choice) - 1]

    job_title = get_validated_input(
        "job title", employees, validate_job_title
    )
    if job_title is None:
        return None

    join_date = get_validated_input(
        "join date (YYYYMMDD)", employees, validate_date
    )
    if join_date is None:
        return None

    employee = {
        "full_name": full_name,
        "phone": phone,
        "email": email,
        "date_of_birth": date_of_birth,
        "department": department,
        "job_title": job_title,
        "join_date": join_date
    }

    return employee


def add_employee(employees):
    employee = get_employee_input(employees)

    # Check whether the user cancelled the operation
    if employee is None:
        print("\nAdd employee operation cancelled.")
        return

    # Update the employee list
    employees.append(employee)

    # Save the new employee to CSV
    save_employees(employees)

    print("\nEmployee added successfully!")