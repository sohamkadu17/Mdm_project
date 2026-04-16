# Statistical Analysis Report (Self-Created Dataset)

## Dataset
A self-created dataset of 300 student records was generated using `analysis.py`.

File: `data/student_performance_dataset.csv`

Fields used:
- age
- study_hours
- attendance_pct
- family_income_k
- exam_score
- attendance_group

## Required Statistical Measures
Computed for numeric fields and saved to:
`outputs/descriptive_statistics.csv`

### Summary Table

| Field | Mean | Mode | Median | Std Dev | Variance | Q1 | Q2 | Q3 | IQR | Range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| age | 21.01 | 21.00 | 21.00 | 2.4787 | 6.1437 | 19.00 | 21.00 | 23.00 | 4.00 | 8.00 |
| study_hours | 4.4950 | 3.39 | 4.51 | 1.6944 | 2.8710 | 3.3175 | 4.51 | 5.5825 | 2.2650 | 8.94 |
| attendance_pct | 76.9401 | 100.00 | 77.165 | 12.0723 | 145.7411 | 68.0875 | 77.165 | 84.99 | 16.9025 | 57.57 |
| family_income_k | 55.2412 | 15.00 | 55.645 | 17.0376 | 290.2798 | 44.8975 | 55.645 | 66.1125 | 21.2150 | 97.22 |
| exam_score | 80.6709 | 100.00 | 81.705 | 12.0216 | 144.5190 | 72.45 | 81.705 | 89.00 | 16.55 | 56.47 |

## Charts
Generated chart files in `outputs/charts`:
- Histograms for each numeric field
- Box plots for each numeric field
- Scatter plot: study_hours vs exam_score
