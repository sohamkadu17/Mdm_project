import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind
from create_dataset import create_dataset

def calculate_statistics(df, numeric_cols):
    """Calculate required descriptive statistics for each numeric column."""
    rows = []

    for col in numeric_cols:
        s = df[col]
        q1 = s.quantile(0.25)
        q2 = s.quantile(0.50)
        q3 = s.quantile(0.75)

        mode_vals = s.mode()
        mode_val = mode_vals.iloc[0] if not mode_vals.empty else np.nan

        rows.append(
            {
                "field": col,
                "mean": s.mean(),
                "mode": mode_val,
                "median": s.median(),
                "std_dev": s.std(ddof=1),
                "variance": s.var(ddof=1),
                "q1": q1,
                "q2_median": q2,
                "q3": q3,
                "interquartile_range": q3 - q1,
                "range": s.max() - s.min(),
            }
        )

    stats_df = pd.DataFrame(rows)
    return stats_df


def create_charts(df, numeric_cols, out_dir="outputs/charts"):
    os.makedirs(out_dir, exist_ok=True)

    for col in numeric_cols:
        # Histogram
        plt.figure(figsize=(7, 4.5))
        plt.hist(df[col], bins=20, edgecolor="black")
        plt.title(f"Histogram of {col}")
        plt.xlabel(col)
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, f"hist_{col}.png"), dpi=150)
        plt.close()

        # Box plot
        plt.figure(figsize=(6, 4.5))
        plt.boxplot(df[col], vert=True, patch_artist=True)
        plt.title(f"Box Plot of {col}")
        plt.ylabel(col)
        plt.tight_layout()
        plt.savefig(os.path.join(out_dir, f"box_{col}.png"), dpi=150)
        plt.close()

    # Scatter plot example for relationship insight.
    plt.figure(figsize=(7, 4.5))
    plt.scatter(df["study_hours"], df["exam_score"], alpha=0.7)
    plt.title("Study Hours vs Exam Score")
    plt.xlabel("study_hours")
    plt.ylabel("exam_score")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "scatter_study_hours_exam_score.png"), dpi=150)
    plt.close()


def run_hypothesis_test(df, alpha=0.05):
    """Run Welch's t-test for exam scores by attendance group."""
    high_scores = df.loc[df["attendance_group"] == "High", "exam_score"]
    low_scores = df.loc[df["attendance_group"] == "Low", "exam_score"]

    t_stat, p_value = ttest_ind(high_scores, low_scores, equal_var=False)

    h0 = "Mean exam scores are equal for High and Low attendance groups."
    h1 = "Mean exam scores are different for High and Low attendance groups."

    decision = "Reject H0" if p_value < alpha else "Fail to reject H0"
    interpretation = (
        "Attendance group has a statistically significant relationship with exam score."
        if p_value < alpha
        else "No statistically significant difference in exam scores between groups."
    )

    return pd.DataFrame(
        [
            {
                "test_name": "Welch Two-Sample t-test",
                "dependent_variable": "exam_score",
                "group_variable": "attendance_group (High vs Low)",
                "alpha": alpha,
                "h0": h0,
                "h1": h1,
                "high_group_n": int(high_scores.shape[0]),
                "low_group_n": int(low_scores.shape[0]),
                "high_group_mean": high_scores.mean(),
                "low_group_mean": low_scores.mean(),
                "t_statistic": t_stat,
                "p_value": p_value,
                "decision": decision,
                "interpretation": interpretation,
            }
        ]
    )



def main():
    os.makedirs("data", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    df = create_dataset(n=300)
    dataset_path = "data/student_performance_dataset.csv"
    df.to_csv(dataset_path, index=False)

    numeric_cols = ["age", "study_hours", "attendance_pct", "family_income_k", "exam_score"]

    stats_df = calculate_statistics(df, numeric_cols)
    stats_path = "outputs/descriptive_statistics.csv"
    stats_df.to_csv(stats_path, index=False)

    hypothesis_df = run_hypothesis_test(df, alpha=0.05)
    hypothesis_path = "outputs/hypothesis_test_results.csv"
    hypothesis_df.to_csv(hypothesis_path, index=False)

    create_charts(df, numeric_cols, out_dir="outputs/charts")

    print("Dataset created:", dataset_path)
    print("Statistics saved:", stats_path)
    print("Hypothesis test saved:", hypothesis_path)
    print("Charts saved in: outputs/charts")


if __name__ == "__main__":
    main()
