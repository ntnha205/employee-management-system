from datetime import datetime, date

def calculate_age(date_of_birth):
    birth_date = datetime.strptime(date_of_birth, "%Y%m%d").date()
    today = datetime.today().date()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age


def calculate_tenure(join_date):
    start_date = datetime.strptime(join_date, "%Y%m%d").date()

    today = date.today()

    years = today.year - start_date.year

    if (today.month, today.day) < (start_date.month, start_date.day):
        years -= 1

    return years


def get_employee_summary(employees):
    if not employees:
        return {
            "total_employees": 0,
            "max_age": "No information available",
            "min_age": "No information available",
            "department_counts": {},
            "longest_tenure": "No information available"
        }

    ages = []
    tenures = []
    department_counts = {}

    for employee in employees:
        age = calculate_age(employee["date_of_birth"])
        ages.append(age)

        tenure = calculate_tenure(employee["join_date"])
        tenures.append(tenure)

        department = employee["department"]

        if department not in department_counts:
            department_counts[department] = 0

        department_counts[department] += 1

    summary = {
        "total_employees": len(employees),
        "max_age": max(ages),
        "min_age": min(ages),
        "department_counts": department_counts,
        "longest_tenure": max(tenures)
    }

    return summary


def display_employee_summary(summary):
    print("\n========== EMPLOYEE SUMMARY ==========")

    print(f"Total employees: {summary['total_employees']}")

    if summary["total_employees"] == 0:
        print("Oldest age: No information available")
        print("Youngest age: No information available")
        print("Employees by department: No information available")
        print("Longest tenure: No information available")
        return

    print(f"Oldest age: {summary['max_age']} years")
    print(f"Youngest age: {summary['min_age']} years")

    print("\nEmployees by department:")
    for department, count in summary["department_counts"].items():
        print(f"- {department}: {count} employee(s)")

    print(f"Longest tenure: {summary['longest_tenure']} years")

    print("======================================")