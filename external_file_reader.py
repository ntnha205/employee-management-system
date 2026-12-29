
import os
import csv
import re
from datetime import datetime

from config import FIELD_NAMES, DEPARTMENTS
from validation_errors import get_error_message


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

    seen_names = set()
    seen_phones = set()
    seen_emails = set()

    def add_error(row_number, field, error_code):
        message = get_error_message(field, error_code)
        errors.append(
            f"Row {row_number}: {field.title()}: {message}"
        )

    try:
        # 3. Open and read the CSV file
        with open(
            file_path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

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

                if not row or all(not value.strip() for value in row):
                    continue

                if len(row) != len(FIELD_NAMES):
                    errors.append(
                        f"Row {row_number}: Incorrect number of columns."
                    )
                    continue

                employee = dict(zip(FIELD_NAMES, row))

                # 6. Check required fields
                field_mapping = {
                    "full_name": "full name",
                    "date_of_birth": "date of birth (yyyymmdd)",
                    "department": "department",
                    "job_title": "job title",
                    "join_date": "join date (yyyymmdd)"
                }

                for field in required_fields:
                    if not employee[field].strip():
                        add_error(
                            row_number,
                            field_mapping[field],
                            "EMPTY"
        )

                # 7. Validate full name
                full_name = employee["full_name"].strip()

                if full_name:
                    name_key = full_name.casefold()

                    if name_key in seen_names:
                        add_error(row_number, "full name", "DUPLICATE")
                    else:
                        seen_names.add(name_key)

                # 8. Validate phone
                phone = employee["phone"].strip()

                if phone:
                    if phone.lower() == "skip":
                        add_error(row_number, "phone", "SKIP_NOT_ALLOWED")

                    elif not re.fullmatch(r"0\d{9}", phone):
                        add_error(row_number, "phone", "INVALID_FORMAT")

                    elif phone in seen_phones:
                        add_error(row_number, "phone", "DUPLICATE")

                    else:
                        seen_phones.add(phone)

                # 9. Validate email
                email = employee["email"].strip()

                if email:
                    if email.lower() == "skip":
                        add_error(row_number, "email", "SKIP_NOT_ALLOWED")

                    elif not re.fullmatch(
                        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(global|tech)",
                        email
                    ):
                        add_error(row_number, "email", "INVALID_FORMAT")

                    elif email.casefold() in seen_emails:
                        add_error(row_number, "email", "DUPLICATE")

                    else:
                        seen_emails.add(email.casefold())

                # 10. Validate date of birth
                date_of_birth = employee["date_of_birth"].strip()

                if date_of_birth:
                    if not re.fullmatch(r"\d{8}", date_of_birth):
                        add_error(
                            row_number,
                            "date of birth (yyyymmdd)",
                            "INVALID_FORMAT"
                        )
                    else:
                        try:
                            datetime.strptime(date_of_birth, "%Y%m%d")
                        except ValueError:
                            add_error(
                                row_number,
                                "date of birth (yyyymmdd)",
                                "INVALID_DATE"
                            )

                # 11. Validate join date
                join_date = employee["join_date"].strip()

                if join_date:
                    if not re.fullmatch(r"\d{8}", join_date):
                        add_error(
                            row_number,
                            "join date (yyyymmdd)",
                            "INVALID_FORMAT"
                        )
                    else:
                        try:
                            datetime.strptime(join_date, "%Y%m%d")
                        except ValueError:
                            add_error(
                                row_number,
                                "join date (yyyymmdd)",
                                "INVALID_DATE"
                            )

                # 12. Validate department
                department = employee["department"].strip()

                if department and department not in DEPARTMENTS:
                    add_error(row_number, "department", "INVALID")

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
            print(f"- {error}")

        return False

    print("CSV file is valid.")
    return True


def read_csv_file(file_path):
    if not validate_csv_file(file_path):
        return None

    try:
        employees = []

        with open(
            file_path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                if not row or all(
                    not value.strip() for value in row.values()
                ):
                    continue

                employees.append(row)

        return employees

    except (PermissionError, UnicodeDecodeError, csv.Error, OSError) as error:
        print(f"Error reading CSV file: {error}")
        return None
