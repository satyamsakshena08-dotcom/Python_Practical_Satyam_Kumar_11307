# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Math": [78, 85, 67, 90, 56, 72, 88, 91, 63, 75, 82, 69, 95, 58, 77, 84, 61, 73, 89, 66],
    "Science": [80, 79, 70, 92, 60, 74, 86, 89, 65, 78, 81, 72, 94, 62, 76, 83, 64, 71, 87, 68],
    "English": [75, 82, 72, 88, 58, 76, 84, 90, 67, 80, 79, 70, 93, 60, 78, 85, 63, 74, 86, 69],
    "Computer": [88, 90, 75, 95, 62, 80, 92, 94, 70, 83, 86, 74, 98, 65, 82, 91, 68, 79, 93, 72],
    "Hindi": [70, 78, 68, 85, 55, 73, 82, 88, 61, 76, 80, 67, 91, 57, 74, 83, 60, 71, 84, 64]
}
df = pd.DataFrame(data)
subjects = ["Math", "Science", "English", "Computer", "Hindi"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(df["Percentage"],
                     bins=[-1, 40, 50, 60, 75, 101],
                     labels=["F", "D", "C", "B", "A"])

averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]])
grade_counts = df["Grade"].value_counts().sort_index()

# 1. Bar chart of average marks
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, label="Average marks")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("average_marks.png", dpi=300)
plt.close()

# 2. Pie chart of grade distribution
plt.figure(figsize=(7, 6))
if grade_counts.sum() > 0:
    top_index = grade_counts.values.argmax()
    explode = [0.1 if i == top_index else 0 for i in range(len(grade_counts))]
    plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
            explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# 3. Histogram of overall percentages
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_results.csv", index=False)
print("\nSaved average_marks.png, grade_distribution.png, percentage_histogram.png")
