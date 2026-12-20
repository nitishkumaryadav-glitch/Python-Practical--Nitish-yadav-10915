import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [
        "Amit", "Rahul", "Ravi", "Neha", "Pooja",
        "Ankit", "Riya", "Sumit", "Aman", "Priya",
        "Karan", "Sneha", "Vikas", "Nisha", "Rohit",
        "Simran", "Arjun", "Kavya", "Mohit", "Anjali"
    ],
    "Python": [80, 70, 60, 90, 85, 55, 75, 65, 88, 92,
               78, 82, 68, 95, 73, 87, 77, 89, 62, 91],
    "Java": [75, 65, 70, 85, 80, 60, 78, 72, 90, 88,
             74, 84, 69, 92, 76, 86, 79, 83, 67, 89],
    "DBMS": [85, 75, 65, 88, 82, 58, 80, 70, 86, 90,
             77, 81, 72, 94, 74, 89, 76, 85, 64, 92],
    "Maths": [70, 80, 75, 92, 78, 65, 82, 68, 84, 95,
              79, 86, 71, 90, 77, 88, 80, 87, 69, 93],
    "English": [78, 72, 68, 85, 88, 62, 79, 75, 90, 87,
                81, 83, 70, 96, 74, 89, 77, 84, 65, 91]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "DBMS", "Maths", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 80:
        return "A"
    elif p >= 60:
        return "B"
    elif p >= 40:
        return "C"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("Student Performance:")
print(df)

print("\nSubject Averages:")
print(df[subjects].mean())

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# Chart 1: Bar Chart
df[subjects].mean().plot(kind="bar", title="Subject Average Marks")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.show()

# Chart 2: Pie Chart
df["Grade"].value_counts().plot(
    kind="pie", autopct="%1.1f%%",
    title="Grade Distribution"
)
plt.ylabel("")
plt.tight_layout()
plt.savefig("pie_chart.png")
plt.show()

# Chart 3: Histogram
df["Percentage"].plot(
    kind="hist", bins=5,
    title="Student Percentage Distribution"
)
plt.xlabel("Percentage")
plt.tight_layout()
plt.savefig("histogram.png")
plt.show()

print("\nAll charts saved successfully!")