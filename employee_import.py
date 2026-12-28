import csv
import os

from config import FILE_NAME, FIELD_NAMES
from external_file_reader import read_csv_file
from employee_management import load_employees


def check_duplicate_employee(employee, employees):
    for existing in employees:

        # Check duplicate full name
        if employee["full_name"].strip().lower() == existing["full_name"].strip().lower():
            return "Duplicate full name"

        # Check duplicate phone
        phone = employee.get("phone", "").strip()

        if phone and phone == existing.get("phone", "").strip():
            return "Duplicate phone"

        # Check duplicate email
        email = employee.get("email", "").strip()

        if email and email.lower() == existing.get("email", "").strip().lower():
            return "Duplicate email"

    return None


def validate_import_employees(import_employees, existing_employees):
    errors = []
    checked_employees = []

    for index, employee in enumerate(import_employees, start=1):

        employees_to_check = existing_employees + checked_employees

        duplicate_error = check_duplicate_employee(
            employee,
            employees_to_check
        )

        if duplicate_error:
            errors.append(
                f"Row {index}: {duplicate_error} - {employee['full_name']}"
            )

        checked_employees.append(employee)

    return errors


def append_employees(import_employees):
    try:
        file_is_empty = (
            not os.path.exists(FILE_NAME)
            or os.path.getsize(FILE_NAME) == 0
        )

        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELD_NAMES)

            if file_is_empty:
                writer.writeheader()

            writer.writerows(import_employees)

        return True

    except (OSError, csv.Error) as error:
        print(f"Error importing employees: {error}")
        return False


def import_employees(file_path):
    # Step 1: Read employees from the external CSV file
    import_data = read_csv_file(file_path)

    if import_data is None:
        print("Failed to read CSV file.")
        return False

    # Step 2: Load existing employees
    existing_employees = load_employees()

    # Step 3: Check for duplicate employees
    errors = validate_import_employees(
        import_data,
        existing_employees
    )

    if errors:
        print("Import failed. The following errors were found:")

        for error in errors:
            print(f"- {error}")

        return False

    # Step 4: Append employees to the main CSV file
    success = append_employees(import_data)

    if success:
        print(f"Successfully imported {len(import_data)} employee(s).")
        return True

    return False