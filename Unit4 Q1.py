from datetime import datetime
from collections import Counter

# Create sample log file
levels = ["INFO", "WARNING", "ERROR"]

with open("server.log", "w") as f:
    for i in range(20):
        level = levels[i % 3]
        f.write(f"2026-12-20 10:{i:02d}:00 {level} Server message {i+1}\n")

# Read and analyze file
with open("server.log", "r") as f:
    data = f.readlines()

words = []
info = warning = error = 0

for line in data:
    words.extend(line.split())

    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

print("Total Lines:", len(data))
print("Total Words:", len(words))
print("Total Characters:", sum(len(x) for x in data))
print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

# Most frequent words
common = Counter(words).most_common(5)

with open("report.txt", "w") as f:
    f.write("SERVER LOG REPORT\n")
    f.write("Total Lines: " + str(len(data)) + "\n")
    f.write("Total Words: " + str(len(words)) + "\n")
    f.write("INFO: " + str(info) + "\n")
    f.write("WARNING: " + str(warning) + "\n")
    f.write("ERROR: " + str(error) + "\n")
    f.write("Top Words: " + str(common))

# Audit file
with open("audit.txt", "a") as f:
    f.write("\nExecuted at: " + str(datetime.now()))

print("Report saved successfully!")