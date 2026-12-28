import re
import csv
import os
from datetime import datetime
from config import DEPARTMENTS, FIELD_NAMES

def validate_full_name(full_name, employees=None):
    if not full_name.strip():
        return False

    if not validate_unique_field(full_name, employees, 'full_name'):
        return False
    return True
    

def validate_phone(phone, employees=None):
    if phone.lower()=="skip":
        return True
    
    if not re.fullmatch(r'0\d{9}', phone):
        return False
    
    if not validate_unique_field(phone, employees, 'phone'):
        return False
    
    return True


def validate_email(email, employees=None):
    if email.lower() == "skip":
        return True

    if not re.fullmatch(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.(global|tech)$', email):
        return False

    if not validate_unique_field(email, employees, 'email'):
        return False

    return True
    

def validate_date(date_string, employees=None):
    if not re.fullmatch(r"\d{8}", date_string):
        return False

    try:
        datetime.strptime(date_string, "%Y%m%d")
        return True

    except ValueError:
        return False


def display_departments():
    print("\nAvailable departments:")

    for index, department in enumerate(DEPARTMENTS, start=1):
        print(f"{index}. {department}")


def validate_department(department, employees=None):
    if not department.strip().isdigit():
        return False

    choice = int(department)

    if 1 <= choice <= len(DEPARTMENTS):
        return True

    return False


def validate_job_title(job_title, employees=None):
    if not job_title.strip():
        return False

    return True


def validate_unique_field(value, employees, field):
    if value.lower() == "skip":
        return True

    for employee in employees:
        existing_value = employee.get(field)

        if not existing_value:
            continue

        if existing_value.lower() == value.lower():
            return False

    return True


def get_validated_input(field_name, employees, validator):
    while True:
        value = input(f"Enter {field_name}: ").strip()

        if value.lower() == "exit":
            return None

        if validator(value, employees):
            return value

        print(f"Invalid {field_name}. Please try again.")


