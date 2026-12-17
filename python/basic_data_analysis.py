import statistics

marks = [85, 90, 78, 95, 82]

# Basic calculations
highest = max(marks)
lowest = min(marks)
total = sum(marks)
average = sum(marks) / len(marks)

# Statistical calculations
median = statistics.median(marks)

# Display results
print("STUDENT MARK ANALYSIS")

print("Highest mark:", highest)
print("Lowest mark:", lowest)
print("Total marks:", total)
print("Average marks:", average)
print("Median marks:", median)
