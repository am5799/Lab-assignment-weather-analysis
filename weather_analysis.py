# This project analyzes weekly temperature data using Python

days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
temps = [38, 40, 39, 42, 41, 37, 36]

average = sum(temps) / len(temps)
highest = max(temps)
lowest = min(temps)

if average > 40:
    weather = "Hot"
else:
    weather = "Moderate"

print("Days:", days)
print("Temperatures:", temps)
print("Average temperature:", average)
print("Highest temperature:", highest)
print("Lowest temperature:", lowest)
print("Weather condition:", weather)