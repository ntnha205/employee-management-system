
from config import DEPARTMENTS


ERROR_MESSAGES = {
    "full name": {
        "EMPTY": "Full name cannot be empty.",
        "DUPLICATE": "This full name already exists in the system.",
    },

    "phone": {
        "INVALID_FORMAT": (
            "Phone number must start with 0 "
            "and contain exactly 10 digits."
        ),
        "DUPLICATE": "This phone number already exists in the system.",
        "SKIP_NOT_ALLOWED": "Phone cannot contain 'skip' in CSV files.",
    },

    "email": {
        "INVALID_FORMAT": (
            "Invalid email format. Email must contain @ "
            "and end with .global or .tech."
        ),
        "DUPLICATE": "This email already exists in the system.",
        "SKIP_NOT_ALLOWED": "Email cannot contain 'skip' in CSV files.",
    },

    "date of birth (yyyymmdd)": {
        "EMPTY": "Date of birth cannot be empty.",
        "INVALID_FORMAT": "Date must contain exactly 8 digits (YYYYMMDD).",
        "INVALID_DATE": "Date is not a valid calendar date.",
    },

    "join date (yyyymmdd)": {
        "EMPTY": "Join date cannot be empty.",
        "INVALID_FORMAT": "Date must contain exactly 8 digits (YYYYMMDD).",
        "INVALID_DATE": "Date is not a valid calendar date.",
    },

    "department": {
        "EMPTY": "Department cannot be empty.",
        "INVALID": "Department does not exist in the department list.",
    },

    "job title": {
        "EMPTY": "Job title cannot be empty.",
    },
}


def get_error_message(field, error_code):
    return ERROR_MESSAGES.get(field, {}).get(
        error_code,
        "Unknown validation error."
    )
