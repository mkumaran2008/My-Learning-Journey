from collections import Counter

# Student marks
marks = [85, 90, 85, 78, 90, 85]

# Count frequency
frequency = Counter(marks)

print("Mark frequencies:", frequency)

# Find top 2 frequent marks
print("Top 2 marks:", frequency.most_common(2))


# Count subject frequency
subjects = ["AI", "Python", "AI", "Data", "Python", "AI"]

subject_count = Counter(subjects)

print("Subject frequencies:", subject_count)
