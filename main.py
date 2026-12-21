
# ==================================================
# RITESH APP
# PROJECT 01: CGPA AND SGPA CALCULATOR
# LANGUAGE: PYTHON
# VERSION: 2.1
# ==================================================

import math


# ---------- INPUT VALIDATION ----------

def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value > 0:
                return value

            print("Enter a number greater than zero.")

        except ValueError:
            print("Invalid input! Enter a whole number.")


def get_positive_float(message):
    while True:
        try:
            value = float(input(message))

            if math.isfinite(value) and value > 0:
                return value

            print("Enter a valid positive number.")

        except ValueError:
            print("Invalid input! Enter a valid number.")


def get_grade_point(message):
    while True:
        try:
            value = float(input(message))

            if math.isfinite(value) and 0 <= value <= 10:
                return value

            print("Grade point must be between 0 and 10.")

        except ValueError:
            print("Enter a valid grade point.")


def get_sgpa(message):
    while True:
        try:
            value = float(input(message))

            if math.isfinite(value) and 0 <= value <= 10:
                return value

            print("SGPA must be between 0 and 10.")

        except ValueError:
            print("Enter a valid SGPA.")


# ---------- SGPA CALCULATOR ----------

def calculate_sgpa():

    print("\n========== SGPA CALCULATOR ==========")

    subjects = get_positive_integer(
        "Enter the number of subjects: "
    )

    total_credits = 0
    total_points = 0

    for i in range(1, subjects + 1):

        print(f"\n--- SUBJECT {i} ---")

        credits = get_positive_float(
            f"Enter credits for subject {i}: "
        )

        grade_point = get_grade_point(
            f"Enter grade point for subject {i}: "
        )

        total_credits += credits
        total_points += credits * grade_point

    sgpa = total_points / total_credits

    print("\n=====================================")
    print("             SGPA RESULT")
    print("=====================================")
    print(f"Total Credits : {total_credits:.2f}")
    print(f"Total Points  : {total_points:.2f}")
    print(f"Your SGPA     : {sgpa:.2f}")
    print("=====================================")


# ---------- CGPA CALCULATOR ----------

def calculate_cgpa():

    print("\n========== CGPA CALCULATOR ==========")

    semesters = get_positive_integer(
        "Enter the number of semesters: "
    )

    total_credits = 0
    total_points = 0

    for i in range(1, semesters + 1):

        print(f"\n--- SEMESTER {i} ---")

        sgpa = get_sgpa(
            f"Enter SGPA for semester {i}: "
        )

        credits = get_positive_float(
            f"Enter total credits for semester {i}: "
        )

        total_credits += credits
        total_points += sgpa * credits

    cgpa = total_points / total_credits

    print("\n=====================================")
    print("             CGPA RESULT")
    print("=====================================")
    print(f"Total Credits : {total_credits:.2f}")
    print(f"Total Points  : {total_points:.2f}")
    print(f"Your CGPA     : {cgpa:.2f}")
    print("=====================================")


# ---------- MAIN MENU ----------

def main():

    while True:

        print("\n=====================================")
        print("       CGPA AND SGPA CALCULATOR")
        print("=====================================")

        print("\nWelcome to Ritesh App!")

        print("\n1. Calculate SGPA")
        print("2. Calculate CGPA")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            calculate_sgpa()

        elif choice == "2":
            calculate_cgpa()

        elif choice == "3":
            print("\nThank you for using Ritesh App!")
            print("Application closed.")
            break

        else:
            print("\nInvalid choice! Select 1, 2, or 3.")


# ---------- START APPLICATION ----------

if __name__ == "__main__":
    main()
