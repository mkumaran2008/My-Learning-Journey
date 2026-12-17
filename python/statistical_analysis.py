import statistics

marks = [80, 90, 80, 70, 90, 80]

# Central tendency
mean = statistics.mean(marks)
median = statistics.median(marks)
mode = statistics.mode(marks)

# Data spread
variance = statistics.pvariance(marks)
std_deviation = statistics.pstdev(marks)

print("STATISTICAL ANALYSIS")

print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)
print("Variance:", round(variance, 2))
print("Standard Deviation:", round(std_deviation, 2))
