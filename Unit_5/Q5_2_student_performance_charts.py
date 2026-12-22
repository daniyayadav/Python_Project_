# Name: Daniya Yadav
# Roll Number: RU-25-10441

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student {i}" for i in range(1, 21)],
    "Python": [78, 85, 92, 67, 73, 88, 95, 61, 76, 81, 69, 90, 84, 72, 87, 93, 65, 79, 82, 74],
    "Java":   [75, 82, 89, 70, 68, 91, 94, 64, 79, 80, 72, 88, 86, 74, 83, 96, 66, 77, 85, 71],
    "SQL":    [80, 87, 90, 65, 75, 86, 92, 62, 78, 84, 70, 89, 83, 76, 88, 94, 68, 81, 79, 73],
    "Maths":  [72, 84, 88, 69, 71, 90, 93, 60, 75, 82, 67, 87, 85, 73, 86, 91, 64, 78, 80, 76],
    "DSA":    [77, 83, 91, 66, 74, 89, 96, 63, 80, 85, 71, 92, 82, 75, 84, 95, 67, 79, 86, 72]
}
df = pd.DataFrame(data)
subjects = ["Python", "Java", "SQL", "Maths", "DSA"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print("Subject averages:\\n", averages)
print("\\nStudent results:\\n", df.to_string(index=False))
print("\\nGrade distribution:\\n", df["Grade"].value_counts())

plt.figure(figsize=(10, 6))
bars = plt.bar(subjects, averages, label="Average marks")
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.title("Average Marks by Subject")
plt.ylabel("Average marks out of 100")
plt.ylim(0, 110)
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

distribution = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(8, 7))
plt.pie(distribution.values, labels=distribution.index, autopct="%1.1f%%",
        explode=[0.08 if i == distribution.values.argmax() else 0 for i in range(len(distribution))],
        startangle=90)
plt.title("Grade Distribution")
plt.legend(distribution.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(9, 6))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()
print("\\nSaved three 300-DPI chart images.")
