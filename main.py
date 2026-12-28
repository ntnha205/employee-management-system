
from employee_management import (
    initialize_csv,
    load_employees,
    search_employees,
    display_search_results,
    add_employee
)

from employee_reporting import (
    get_employee_summary,
    display_employee_summary
)

from employee_import import import_employees


def display_welcome_message():
    print("\n======================================")
    print("Welcome to Employee Management System!")
    print("======================================")


def display_menu():
    print("\n========== MAIN MENU ==========")
    print("1. Search employee")
    print("2. Add employee")
    print("3. Import employees from CSV")
    print("4. Exit")
    print("===============================")


def get_user_choice():
    return input("Enter your choice (1-4): ").strip()


def main():
    initialize_csv()

    employees = load_employees()

    display_welcome_message()

    summary = get_employee_summary(employees)
    display_employee_summary(summary)

    # Main program loop
    while True:
        display_menu()

        choice = get_user_choice()

        if choice == "1":
            # Search employees
            keyword = input("\nEnter employee name to search: ").strip()
            results = search_employees(employees, keyword)
            display_search_results(results)

        elif choice == "2":
            add_employee(employees)

            employees = load_employees()

        elif choice == "3":
            # Import employees from external CSV
            file_path = input("Enter external CSV file path: ").strip()

            success = import_employees(file_path)

            if success:
                employees = load_employees()

                # Update employee summary
                summary = get_employee_summary(employees)
                display_employee_summary(summary)

        elif choice == "4":
            print("Thank you for using Employee Management System!")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
