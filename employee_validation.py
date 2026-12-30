
import re
from datetime import datetime

from config import DEPARTMENTS
from validation_errors import get_error_message


def validate_full_name(full_name, employees=None):
    errors = []

    if not full_name.strip():
        errors.append("EMPTY")
    elif not validate_unique_field(
        full_name, employees, "full_name"
    ):
        errors.append("DUPLICATE")

    return errors


def validate_phone(phone, employees=None):
    errors = []

    if not phone or phone.lower() == "skip":
        return errors

    if not re.fullmatch(r"0\d{9}", phone):
        errors.append("INVALID_FORMAT")
    elif not validate_unique_field(phone, employees, "phone"):
        errors.append("DUPLICATE")

    return errors


def validate_email(email, employees=None):
    errors = []

    if not email or email.lower() == "skip":
        return errors

    if not re.fullmatch(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(global|tech)",
        email
    ):
        errors.append("INVALID_FORMAT")
    elif not validate_unique_field(email, employees, "email"):
        errors.append("DUPLICATE")

    return errors


def validate_date(date_string, employees=None):
    errors = []

    if not re.fullmatch(r"\d{8}", date_string):
        errors.append("INVALID_FORMAT")
        return errors

    try:
        datetime.strptime(date_string, "%Y%m%d")
    except ValueError:
        errors.append("INVALID_DATE")

    return errors


def display_departments():
    print("\nAvailable departments:")

    for index, department in enumerate(DEPARTMENTS, start=1):
        print(f"{index}. {department}")


def validate_department(department, employees=None):
    errors = []

    if not department.isdigit():
        errors.append("NOT_NUMBER")
        return errors

    choice = int(department)

    if not 1 <= choice <= len(DEPARTMENTS):
        errors.append("OUT_OF_RANGE")

    return errors


def validate_job_title(job_title, employees=None):
    errors = []

    if not job_title.strip():
        errors.append("EMPTY")

    return errors


def validate_unique_field(value, employees, field):
    if not value or value.lower() == "skip":
        return True

    if employees is None:
        return True

    for employee in employees:
        existing_value = employee.get(field, "").strip()

        if existing_value and existing_value.casefold() == value.strip().casefold():
            return False

    return True


def get_validated_input(field_name, employees, validator):
    while True:
        value = input(f"Enter {field_name}: ").strip()

        if value.lower() == "exit" :
            return None

        errors = validator(value, employees)

        if not errors:
            return value

        print(f"\n{field_name.title()} validation failed:")

        for error in errors:
            message = get_error_message(
                field_name.lower(),
                error
            )
            print(f"- {message}")

