from datetime import date, datetime

# Today's date
today = date.today()

print("Today's date:", today)

# Current date and time
now = datetime.now()

print("Current time:", now.strftime("%H:%M"))

# Formatted date
print("Formatted date:", now.strftime("%d-%m-%Y"))

# Calculate days between dates
exam_date = date(2026, 12, 19)

difference = exam_date - today

print("Days until exam:", difference.days)
