# ==========================================
# Task 3: Numeric Variables
# ==========================================
marks = 85
total_marks = 100
percentage = (marks / total_marks) * 100

print("--- Task 3: Basic Numeric Operations ---")
print(f"Percentage: {round(percentage)}%")
print(f"Absolute of -5: {abs(-5)}")
print(f"2 to the power of 3: {pow(2, 3)}")
print("-" * 40)

# Challenge: Ask user for two numbers and calculate their sum, average, and product.
print("--- Task 3 Challenge ---")
# Hardcoding the input for demonstration, but you can use input() if running interactively.
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
num1 = 15.5
num2 = 4.5
print(f"Assuming User Input 1: {num1}")
print(f"Assuming User Input 2: {num2}")

sum_nums = num1 + num2
avg_nums = sum_nums / 2
prod_nums = num1 * num2

print(f"Sum: {sum_nums}")
print(f"Average: {avg_nums}")
print(f"Product: {prod_nums}")
print("=" * 40 + "\n")


# ==========================================
# Task 5: Date/Time Variables
# ==========================================
from datetime import datetime
import pytz

print("--- Task 5: Basic Date/Time Operations ---")
# Forcing Pakistan Time (Asia/Karachi) since Colab runs on UTC
tz_PKT = pytz.timezone('Asia/Karachi')
now = datetime.now(tz_PKT)
print("Current date and time:", now.strftime("%Y-%m-%d %H:%M:%S"))
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)

date_str = "2024-09-21"
date_obj = datetime.strptime(date_str, "%Y-%m-%d")
print("Parsed Date:", date_obj)
print("-" * 40)

# Challenge: Calculate the number of days between two dates entered by the user.
print("--- Task 5 Challenge ---")
# Hardcoding inputs for demonstration.
# start_input = input("Enter start date (YYYY-MM-DD): ")
# end_input = input("Enter end date (YYYY-MM-DD): ")
start_input = "2026-05-01"
end_input = "2026-05-15"

print(f"Start Date: {start_input}")
print(f"End Date: {end_input}")

start_date = datetime.strptime(start_input, "%Y-%m-%d")
end_date = datetime.strptime(end_input, "%Y-%m-%d")

# Subtracting dates gives a timedelta object
difference = end_date - start_date
print(f"Difference in days: {difference.days} days")
print("=" * 40)
