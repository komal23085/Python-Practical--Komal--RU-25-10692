# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent

# 20 students and marks in five subjects.
data = {
    "Student": [f"Student_{i}" for i in range(1, 21)],
    "Python": [85, 78, 92, 67, 73, 88, 56, 95, 81, 69, 76, 84, 90, 62, 71, 87, 93, 58, 79, 82],
}
data["Maths"] = [78, 82, 89, 65, 70, 91, 60, 94, 75, 68, 80, 86, 88, 64, 72, 85, 96, 59, 77, 83]
data["English"] = [80, 75, 91, 72, 69, 85, 63, 92, 78, 70, 82, 88, 90, 66, 74, 86, 94, 61, 79, 84]
data["DBMS"] = [88, 79, 94, 68, 74, 90, 58, 97, 83, 71, 77, 89, 92, 65, 73, 88, 95, 60, 81, 86]
data["Computer_Networks"] = [82, 80, 90, 70, 72, 87, 61, 93, 79, 67, 81, 85, 89, 63, 75, 84, 92, 57, 78, 85]

df = pd.DataFrame(data)
subjects = ["Python", "Maths", "English", "DBMS", "Computer_Networks"]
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
df.to_csv(folder / "student_performance.csv", index=False)

print("--- STUDENT PERFORMANCE ---")
print(df.to_string(index=False))
print("\nSubject averages:")
print(df[subjects].mean())
print("\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())

# Chart 1: Bar chart of average marks by subject.
averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.xticks(rotation=20)
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
             f"{bar.get_height():.1f}", ha="center")
plt.tight_layout()
plt.savefig(folder / "subject_average_bar.png", dpi=300)
plt.close()

# Chart 2: Pie chart of grade distribution with the largest slice exploded.
grade_counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if count == grade_counts.max() else 0 for count in grade_counts]
plt.figure(figsize=(7, 6))
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=explode, startangle=90)
plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig(folder / "grade_distribution_pie.png", dpi=300)
plt.close()

# Chart 3: Histogram of overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=10, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig(folder / "overall_percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved three high-resolution chart images in Unit_5.")
