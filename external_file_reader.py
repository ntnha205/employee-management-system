import os
import csv
import re
from datetime import datetime

from config import FIELD_NAMES, DEPARTMENTS


def validate_csv_file(file_path):
   
    # 1. Check whether the file exists
    if not os.path.isfile(file_path):
        print("Error: File does not exist.")
        return False

    # 2. Check the file extension
    if not file_path.lower().endswith(".csv"):
        print("Error: File must have a .csv extension.")
        return False
    errors = []
    required_fields = [
        "full_name",
        "date_of_birth",
        "department",
        "job_title",
        "join_date"
    ]

    # Store previously encountered values to check duplicates
    seen_names = set()
    seen_phones = set()
    seen_emails = set()

    try:

        # 3. Open and read the CSV file
        with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)

            # 4. Check the CSV header
            header = next(reader, None)
            if header is None:
                print("Error: CSV file is empty.")
                return False

            if header != FIELD_NAMES:
                print("Error: CSV header does not match the required format.")
                print("Expected header:", FIELD_NAMES)
                return False

            # 5. Validate each employee record
            for row_number, row in enumerate(reader, start=2):

                # Skip completely empty rows
                if not row or all(not value.strip() for value in row):
                    continue

                # Check the number of columns
                if len(row) != len(FIELD_NAMES):
                    errors.append(
                        f"Row {row_number}: Incorrect number of columns."
                    )
                    continue

                # Convert the row into a dictionary
                employee = dict(zip(FIELD_NAMES, row))

                # 6. Check required fields
                for field in required_fields:
                    if not employee[field].strip():
                        errors.append(
                            f"Row {row_number}: {field} cannot be empty."
                        )

                # 7. Validate full name
                full_name = employee["full_name"].strip()

                if full_name:
                    name_key = full_name.casefold()

                    if name_key in seen_names:
                        errors.append(
                            f"Row {row_number}: Duplicate employee name."
                        )
                    else:
                        seen_names.add(name_key)

                # 8. Validate phone number
                phone = employee["phone"].strip()

                if phone:
                    if not re.fullmatch(r"\d{10}", phone):
                        errors.append(
                            f"Row {row_number}: Phone number must contain exactly 10 digits."
                        )
                    elif phone in seen_phones:
                        errors.append(
                            f"Row {row_number}: Duplicate phone number."
                        )
                    else:
                        seen_phones.add(phone)

                # 9. Validate email
                email = employee["email"].strip()

                if email:
                    email_key = email.casefold()

                    if email.lower() == "skip":
                        errors.append(
                            f"Row {row_number}: Email cannot contain 'skip'."
                        )

                    elif not re.fullmatch(
                        r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(global|tech)$",
                        email
                    ):
                        errors.append(
                            f"Row {row_number}: Invalid email address."
                        )

                    elif email_key in seen_emails:
                        errors.append(
                            f"Row {row_number}: Duplicate email address."
                        )

                    else:
                        seen_emails.add(email_key)

                # 10. Validate date of birth
                date_of_birth = employee["date_of_birth"].strip()

                if date_of_birth:
                    try:
                        if not re.fullmatch(r"\d{8}", date_of_birth):
                            raise ValueError

                        datetime.strptime(date_of_birth, "%Y%m%d")

                    except ValueError:
                        errors.append(
                            f"Row {row_number}: Invalid date of birth. "
                            "Expected format: YYYYMMDD."
                        )

                # 11. Validate join date
                join_date = employee["join_date"].strip()

                if join_date:
                    try:
                        if not re.fullmatch(r"\d{8}", join_date):
                            raise ValueError

                        datetime.strptime(join_date, "%Y%m%d")

                    except ValueError:
                        errors.append(
                            f"Row {row_number}: Invalid join date. "
                            "Expected format: YYYYMMDD."
                        )

                # 12. Validate department
                department = employee["department"].strip()

                if department and department not in DEPARTMENTS:
                    errors.append(
                        f"Row {row_number}: Invalid department."
                    )

    except PermissionError:
        print("Error: Permission denied. Cannot access this file.")
        return False

    except UnicodeDecodeError:
        print("Error: File encoding is not supported.")
        return False

    except csv.Error:
        print("Error: Unable to read CSV file.")
        return False

    except OSError:
        print("Error: An error occurred while opening the file.")
        return False

    # 13. Display validation results
    if errors:
        print("\nCSV file validation failed:")

        for error in errors:
            print("-", error)

        return False

    print("CSV file is valid.")
    return True


def read_csv_file(file_path):
    if not validate_csv_file(file_path):
        return None
    
    try:
        employees = []
        with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                # Skip completely empty rows
                if not row or all(not value.strip() for value in row.values()):
                    continue

                employees.append(row)
        return employees

    except (PermissionError, UnicodeDecodeError, csv.Error, OSError) as error:
        print(f"Error reading CSV file: {error}")
        return None