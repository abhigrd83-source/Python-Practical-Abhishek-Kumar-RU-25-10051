# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Math": [78, 85, 67, 90, 56, 72, 88, 91, 63, 75, 82, 69, 95, 58, 77, 84, 73, 89, 61, 80],
    "Python": [82, 79, 70, 94, 60, 75, 86, 93, 65, 78, 88, 71, 97, 62, 81, 85, 76, 90, 68, 83],
    "AI": [80, 88, 72, 92, 59, 74, 90, 95, 66, 79, 84, 73, 96, 64, 82, 87, 78, 91, 69, 85],
    "DBMS": [76, 83, 68, 89, 55, 71, 85, 92, 62, 74, 80, 70, 94, 60, 78, 82, 72, 88, 65, 81],
    "English": [85, 90, 75, 91, 65, 78, 88, 94, 70, 82, 86, 76, 93, 67, 84, 89, 79, 92, 72, 87]
}

df = pd.DataFrame(data)
subjects = ["Math", "Python", "AI", "DBMS", "English"]

# Calculate subject averages, total scores and percentages.
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)
subject_averages = df[subjects].mean()

# Chart 1: Colored bar chart with average marks and value labels.
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, subject_averages, label="Average marks")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
             f"{bar.get_height():.1f}", ha="center", va="bottom")
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

# Chart 2: Grade distribution pie chart with the largest slice exploded.
grade_counts = df["Grade"].value_counts()
largest_grade = grade_counts.idxmax()
explode_values = [0.1 if grade == largest_grade else 0 for grade in grade_counts.index]

plt.figure(figsize=(7, 7))
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode_values, startangle=90)
plt.title("Percentage Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# Chart 3: Histogram of overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Student percentages")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print(df[["Name", "Total", "Percentage", "Grade"]])
print("\nSubject averages:\n", subject_averages)
print("\nGrade distribution:\n", grade_counts)
print("Saved all three high-resolution chart images.")
