# Statistical Analysis Documentation

## 1. Objective
This project demonstrates descriptive statistical analysis and visualization on a dataset created from scratch (as allowed in the assignment: download from a government source or create your own dataset).

The following requirements are covered:
1. Mean
2. Mode
3. Median
4. Standard Deviation
5. Variance
6. Quartiles
7. Interquartile Range (IQR)
8. Range
9. Different chart types (Histogram, Box Plot, and one additional Scatter Plot)

## 2. Dataset Description
A synthetic student-performance dataset was generated using Python for 300 records.

Source file:
- data/student_performance_dataset.csv

Fields:
- age: Student age (years)
- study_hours: Daily study hours
- attendance_pct: Attendance percentage
- family_income_k: Family monthly income (thousand INR)
- exam_score: Exam score (0 to 100)
- attendance_group: High or Low attendance group (threshold = 75)

## 3. Tools and Libraries
- Python 3
- NumPy
- Pandas
- Matplotlib

Dependency file:
- requirements.txt

## 4. Methodology
1. Generate dataset using random but realistic distributions.
2. Save generated data to data/student_performance_dataset.csv.
3. Compute required descriptive statistics for numeric fields:
   - age
   - study_hours
   - attendance_pct
   - family_income_k
   - exam_score
4. Save statistics table to outputs/descriptive_statistics.csv.
5. Generate visualizations (Histogram and Box Plot for each numeric field, plus Scatter Plot).

Main script:
- analysis.py

## 5. Statistical Formulas Used
For a variable x with n observations x1, x2, ..., xn:

- Mean:
  mean = (sum of xi) / n

- Median:
  Middle value after sorting (or average of two middle values if n is even)

- Mode:
  Most frequent value

- Sample Variance:
  variance = [sum of (xi - mean)^2] / (n - 1)

- Sample Standard Deviation:
  std_dev = sqrt(variance)

- Quartiles:
  - Q1 = 25th percentile
  - Q2 = 50th percentile (median)
  - Q3 = 75th percentile

- Interquartile Range:
  IQR = Q3 - Q1

- Range:
  range = max(x) - min(x)

## 6. Output Files
- Dataset:
  - data/student_performance_dataset.csv
- Statistical measures:
  - outputs/descriptive_statistics.csv
- Charts directory:
  - outputs/charts

Charts generated:
- Histograms:
  - hist_age.png
  - hist_study_hours.png
  - hist_attendance_pct.png
  - hist_family_income_k.png
  - hist_exam_score.png
- Box Plots:
  - box_age.png
  - box_study_hours.png
  - box_attendance_pct.png
  - box_family_income_k.png
  - box_exam_score.png
- Additional chart:
  - scatter_study_hours_exam_score.png

## 7. How to Run
From the project root folder:

1. Install dependencies:
   python -m pip install -r requirements.txt

2. Run analysis:
   python analysis.py

## 8. Reproducibility and Notes
- The script uses a fixed random seed (42), so results are reproducible.
- Dataset is self-created according to assignment option.
- If your editor shows import warnings but script runs fine, select the same Python interpreter used for package installation.

## 9. Quick Submission Checklist
- analysis.py
- data/student_performance_dataset.csv
- outputs/descriptive_statistics.csv
- outputs/charts (all generated images)
- DOCUMENTATION.md
- requirements.txt
