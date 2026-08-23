import pandas as pd
import numpy as np


def overview(df):
    summary = pd.DataFrame(
        {
            "Data Type": df.dtypes,
            "Missing Values": df.isnull().sum(),
            "Missing %": (df.isnull().sum() / len(df)) * 100,
            "Unique Values": df.nunique(),
            "Skewness": df.skew(numeric_only=True),
        }
    )
    print("====DATASET OVERVIEW====")
    print(summary)
    print("====NUMERICAL OVERVIEW====")
    print(df.describe())


def detect_outlier(df, method="iqr", upper_q=0.75, lower_q=0.25, threshold=1.5):
    num_df = df.select_dtypes(include=np.number)
    outlier_summary = {}
    for col in num_df.columns:
        if method == "iqr":
            if upper_q > 1:
                upper_q = upper_q / 100
            if lower_q > 1:
                lower_q = lower_q / 100
            iqr = upper_q - lower_q
            count = (
                (num_df[col] < (lower_q - threshold * iqr))
                | (num_df[col] > (upper_q + threshold * iqr))
            ).sum()
        elif method == "zscore":
            z_score = (num_df[col] - num_df[col].mean()) / num_df[col].std()
            count = (z_score.abs() > threshold).sum()

        outlier_summary[col] = count
    print("====OUTLIER COUNT====")
    outlier_df = pd.DataFrame.from_dict(
        outlier_summary, orient="index", columns=["Outlier Count"]
    )
    print(outlier_df[outlier_df["Outlier Count"] > 0])
    return outlier_df
