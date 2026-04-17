# Statistical Analysis Report (Project Dataset)

## 1. Dataset Introduction
This project uses a self-created student performance dataset for statistical analysis.

- The dataset contains 300 student records.
- It captures student profile and academic factors such as age, study hours, attendance, family income, and exam scores.
- Data is used to study performance trends and relationships between attendance and exam outcomes.
- The dataset represents an education-focused real-world style analysis task.
- It is used to apply descriptive statistics, visualization, and hypothesis testing.

Dataset file:
- data/student_performance_dataset.csv

## 2. Statistical Analysis Using Python
```python
import pandas as pd
import matplotlib.pyplot as plt

# Load project dataset
df = pd.read_csv("data/student_performance_dataset.csv")

# Numeric columns used for statistical analysis
cols = ["age", "study_hours", "attendance_pct", "family_income_k", "exam_score"]

# 1. Mean
print("Mean:\n", df[cols].mean(), "\n")

# 2. Median
print("Median:\n", df[cols].median(), "\n")

# 3. Mode
print("Mode:\n", df[cols].mode().iloc[0], "\n")

# 4. Standard Deviation
print("Standard Deviation:\n", df[cols].std(), "\n")

# 5. Variance
print("Variance:\n", df[cols].var(), "\n")

# 6. Quartiles
print("Quartiles:\n", df[cols].quantile([0.25, 0.5, 0.75]), "\n")

# 7. IQR
iqr = df[cols].quantile(0.75) - df[cols].quantile(0.25)
print("IQR:\n", iqr, "\n")

# 8. Range
range_val = df[cols].max() - df[cols].min()
print("Range:\n", range_val, "\n")

# 9. Histogram (Exam Score)
plt.hist(df["exam_score"], bins=20, edgecolor="black")
plt.title("Histogram of Exam Score")
plt.xlabel("Exam Score")
plt.ylabel("Frequency")
plt.show()

# 10. Box Plot (Attendance %)
plt.boxplot(df["attendance_pct"])
plt.title("Box Plot of Attendance Percentage")
plt.ylabel("Attendance %")
plt.show()
```

## 3. Output (From Project Results)

### Mean
- age: 20.993333
- study_hours: 4.538933
- attendance_pct: 77.262967
- family_income_k: 54.669433
- exam_score: 80.711967

### Median
- age: 21.000000
- study_hours: 4.485000
- attendance_pct: 77.585000
- family_income_k: 54.090000
- exam_score: 81.320000

### Mode
- age: 23.0
- study_hours: 0.5
- attendance_pct: 100.0
- family_income_k: 15.0
- exam_score: 100.0

### Standard Deviation
- age: 2.568126
- study_hours: 1.801245
- attendance_pct: 11.706454
- family_income_k: 17.905235
- exam_score: 12.333888

### Variance
- age: 6.595273
- study_hours: 3.244482
- attendance_pct: 137.041076
- family_income_k: 320.597446
- exam_score: 152.124782

### Quartiles (Q1, Q2, Q3)
- age: 19.0000, 21.0000, 23.0000
- study_hours: 3.4250, 4.4850, 5.8025
- attendance_pct: 69.4350, 77.5850, 85.2150
- family_income_k: 42.0725, 54.0900, 67.0650
- exam_score: 72.5225, 81.3200, 90.1725

### IQR
- age: 4.0000
- study_hours: 2.3775
- attendance_pct: 15.7800
- family_income_k: 24.9925
- exam_score: 17.6500

### Range
- age: 8.00
- study_hours: 9.05
- attendance_pct: 59.09
- family_income_k: 92.77
- exam_score: 60.92

## 4. Charts
- Histogram shows the distribution and spread of values (for example, exam scores).
- Box plot displays median, quartiles, overall spread, and possible outliers.

Example chart interpretation:
- Histogram X-axis: Exam Score
- Histogram Y-axis: Frequency (Number of Students)
- Box Plot Y-axis: Attendance Percentage

Generated chart folder:
- outputs/charts

## 5. Hypothesis Testing (t-test)

### Objective
To test whether the mean exam scores differ between students with High attendance and Low attendance.

### Hypotheses
- H0: Mean exam scores are equal for High and Low attendance groups.
- H1: Mean exam scores are different for High and Low attendance groups.

### Test Used
- Welch Two-Sample t-test

### Test Statistic Formula
t = (x1 - x2) / sqrt((s1^2 / n1) + (s2^2 / n2))

Where:
- x1, x2 = sample means of two groups
- s1, s2 = sample standard deviations
- n1, n2 = sample sizes

### Project Test Result
- High attendance group (n = 174), mean exam score = 82.9876
- Low attendance group (n = 126), mean exam score = 77.5694
- t-statistic = 3.7992
- p-value = 0.000181
- alpha = 0.05
- Decision: Reject H0

### Hypothesis Testing Conclusion
Since p-value is less than 0.05, there is sufficient statistical evidence to reject the null hypothesis.

### Final Conclusion
The mean exam scores are significantly different between High and Low attendance groups. Students with higher attendance show better average exam performance in this dataset.
