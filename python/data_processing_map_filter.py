marks = [35, 85, 42, 28, 90]

# FILTER: SELECT PASSING MARKS
passed = list(filter(lambda mark: mark >= 40, marks))

print("Passed marks:", passed)

# MAP: ADD BONUS MARKS
updated = list(map(lambda mark: mark + 5, passed))

print("Updated marks:", updated)

# FILTER: SELECT HIGH MARKS
high_marks = list(filter(lambda mark: mark >= 80, marks))

print("High marks:", high_marks)
