import numpy as np
import pandas as pd
RNG = np.random.default_rng(40)

def create_dataset(n=300):
    """Create a synthetic student performance dataset."""
    ages = RNG.integers(17, 26, size=n)
    study_hours = np.clip(RNG.normal(loc=4.5, scale=1.7, size=n), 0.5, 10)
    attendance_pct = np.clip(RNG.normal(loc=78, scale=12, size=n), 35, 100)

    # Income in thousand INR per month.
    family_income_k = np.clip(RNG.normal(loc=55, scale=18, size=n), 15, 140)

    # Exam score model with noise.
    noise = RNG.normal(loc=0, scale=7, size=n)
    exam_score = (
        25
        + 5.5 * study_hours
        + 0.35 * attendance_pct
        + 0.08 * family_income_k
        + noise
    )
    exam_score = np.clip(exam_score, 0, 100)

    # Attendance group used for hypothesis testing.
    attendance_group = np.where(attendance_pct >= 75, "High", "Low")

    df = pd.DataFrame(
        {
            "age": ages,
            "study_hours": np.round(study_hours, 2),
            "attendance_pct": np.round(attendance_pct, 2),
            "family_income_k": np.round(family_income_k, 2),
            "exam_score": np.round(exam_score, 2),
            "attendance_group": attendance_group,
        }
    )
    return df
