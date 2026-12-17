# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 26)],
    "Python": [85, 72, 90, 65, 78, 88, 56, 92, 74, 81, 69, 95, 60, 83, 77, 89, 68, 91, 73, 80, 86, 58, 94, 76, 82],
    "Maths": [78, 68, 88, 70, 75, 82, 62, 96, 71, 79, 65, 91, 57, 85, 80, 87, 66, 93, 72, 77, 84, 60, 90, 74, 81],
    "AI": [90, 75, 92, 68, 80, 85, 59, 94, 76, 84, 70, 97, 63, 88, 79, 91, 72, 95, 74, 82, 89, 61, 96, 78, 86],
    "English": [82, 80, 86, 72, 77, 90, 64, 89, 75, 83, 71, 93, 66, 84, 81, 88, 69, 92, 78, 85, 87, 62, 95, 79, 83],
    "Computer": [88, 74, 95, 69, 82, 91, 61, 98, 78, 86, 73, 96, 64, 90, 84, 93, 70, 97, 76, 85, 92, 63, 99, 81, 89]
}

df = pd.DataFrame(data)
subjects = ["Python", "Maths", "AI", "English", "Computer"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(assign_grade)

print("Student performance:")
print(df)
print("\nSubject averages:")
print(df[subjects].mean())
print("\nGrade distribution:")
print(df["Grade"].value_counts())

# Chart 1: Subject average bar chart.
averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages)
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--", alpha=0.5)
for bar, value in zip(bars, averages):
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
             f"{value:.1f}", ha="center")
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# Chart 2: Grade distribution pie chart with largest slice exploded.
grade_counts = df["Grade"].value_counts().sort_index()
largest_index = grade_counts.values.argmax()
explode = [0.1 if i == largest_index else 0 for i in range(len(grade_counts))]
plt.figure(figsize=(7, 6))
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# Chart 3: Overall percentage histogram.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("\nSaved 3 charts and student_performance.csv")
