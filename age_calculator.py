"""
Age Calculator
Calculates your exact age in years, months, and days.
"""

from datetime import date

def calculate_age(birth_date):
    today = date.today()

    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        import calendar
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month != 1 else today.year - 1
        days += calendar.monthrange(prev_year, prev_month)[1]
        months -= 1

    if months < 0:
        months += 12
        years -= 1

    return years, months, days

def main():
    print("=== Age Calculator ===")
    try:
        y = int(input("Birth Year (YYYY): "))
        m = int(input("Birth Month (1-12): "))
        d = int(input("Birth Day (1-31): "))
        birth = date(y, m, d)
        years, months, days = calculate_age(birth)
        print(f"\nYour age is: {years} years, {months} months, and {days} days.")
    except ValueError:
        print("Invalid date entered.")

if __name__ == "__main__":
    main()
