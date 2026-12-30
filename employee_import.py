
import csv
import os

from config import FILE_NAME, FIELD_NAMES
from external_file_reader import read_csv_file
from employee_management import load_employees
from validation_errors import get_error_message


def check_duplicate_employee(employee, employees):
    errors = []

    fields = {
        "full_name": "full name",
        "phone": "phone",
        "email": "email"
    }

    for field, error_field in fields.items():
        value = employee.get(field, "").strip()

        if not value:
            continue

        for existing in employees:
            existing_value = existing.get(field, "").strip()

            if not existing_value:
                continue

            if value.casefold() == existing_value.casefold():
                errors.append((error_field, "DUPLICATE"))
                break

    return errors


def validate_import_employees(import_employees, existing_employees):
    errors = []
    checked_employees = []

    for index, employee in enumerate(import_employees, start=1):
        employees_to_check = existing_employees + checked_employees

        duplicate_errors = check_duplicate_employee(
            employee,
            employees_to_check
        )

        for field, error_code in duplicate_errors:
            message = get_error_message(field, error_code)

            errors.append(
                f"Record {index}: {field.title()}: {message}"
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
    # Step 1: Read and validate external CSV
    import_data = read_csv_file(file_path)

    if import_data is None:
        print("Failed to read CSV file.")
        return False

    # Step 2: Load existing employees
    existing_employees = load_employees()

    # Step 3: Check duplicate employees
    errors = validate_import_employees(
        import_data,
        existing_employees
    )

    if errors:
        print("\nImport failed. The following errors were found:")

        for error in errors:
            print(f"- {error}")

        return False

    # Step 4: Append employees to the main CSV file
    success = append_employees(import_data)

    if success:
        print(f"Successfully imported {len(import_data)} employee(s).")
        return True

    return False
