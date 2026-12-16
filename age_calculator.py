# Importing modules
from datetime import date, datetime
import calendar

# Get today's date
today = date.today()

# Taking DOB input and converting it
try:
    dob = input("Enter your Date of Birth (DD-MM-YYYY): ")
    dob = datetime.strptime(dob, "%d-%m-%Y").date()

    if dob > today:
        print("Future date is not allowed.")

    else:
        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1

            previous_month = today.month - 1
            previous_year = today.year

            if previous_month == 0:
                previous_month = 12
                previous_year -= 1

            days_in_previous_month = calendar.monthrange(
                previous_year, previous_month
            )[1]

            days = today.day - min(dob.day, days_in_previous_month)
            days += days_in_previous_month

        if months < 0:
            years -= 1
            months += 12

        # Calculating age
        year_text = "year" if years == 1 else "years"
        month_text = "month" if months == 1 else "months"
        day_text = "day" if days == 1 else "days"

        print(f"Your age: {years} {year_text}, {months} {month_text}, and {days} {day_text}.")
        
# Handling invalid dates
except ValueError:
    print("Invalid date! Please enter a valid date.")