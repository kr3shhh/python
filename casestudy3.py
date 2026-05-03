# Student Performance Analysis System

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Generate Sample Data
# -------------------------------
np.random.seed(42)

students = [f"Student_{i}" for i in range(1, 21)]
subjects = ["Math", "Science", "English", "History", "Computer"]

# Generate random scores (0–100)
data = np.random.randint(40, 100, size=(len(students), len(subjects)))

df = pd.DataFrame(data, columns=subjects)
df.insert(0, "Student", students)

print("\n--- Student Data ---")
print(df)

# -------------------------------
# 2. Statistical Analysis
# -------------------------------
print("\n--- Statistical Analysis ---")

stats = pd.DataFrame({
    "Mean": df[subjects].mean(),
    "Median": df[subjects].median(),
    "Std Dev": df[subjects].std()
})

print(stats)

# Total score per student
df["Total"] = df[subjects].sum(axis=1)

# -------------------------------
# 3. Identify High & Low Performers
# -------------------------------
top_students = df.sort_values(by="Total", ascending=False).head(3)
low_students = df.sort_values(by="Total").head(3)

print("\n--- Top Performers ---")
print(top_students[["Student", "Total"]])

print("\n--- Low Performers ---")
print(low_students[["Student", "Total"]])

# -------------------------------
# 4. Subject-wise Comparison
# -------------------------------
subject_avg = df[subjects].mean()

print("\n--- Subject-wise Average ---")
print(subject_avg)

# -------------------------------
# 5. Visualization
# -------------------------------

# Bar Chart: Subject Averages
plt.figure()
subject_avg.plot(kind='bar')
plt.title("Average Scores per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.show()

# Line Plot: Student Total Scores
plt.figure()
plt.plot(df["Student"], df["Total"], marker='o')
plt.xticks(rotation=45)
plt.title("Total Scores of Students")
plt.xlabel("Students")
plt.ylabel("Total Score")
plt.show()

# Histogram: Score Distribution
plt.figure()
df[subjects].plot(kind='hist', bins=10, alpha=0.7)
plt.title("Score Distribution")
plt.xlabel("Marks")
plt.show()

# Pie Chart: Subject Contribution (Average)
plt.figure()
subject_avg.plot(kind='pie', autopct='%1.1f%%')
plt.title("Subject Contribution to Overall Performance")
plt.ylabel("")
plt.show()

# -------------------------------
# 6. Insights
# -------------------------------
print("\n--- Insights ---")

print(f"Best Performing Subject: {subject_avg.idxmax()}")
print(f"Weakest Subject: {subject_avg.idxmin()}")

print("Top Student:", top_students.iloc[0]["Student"])
print("Lowest Student:", low_students.iloc[0]["Student"])