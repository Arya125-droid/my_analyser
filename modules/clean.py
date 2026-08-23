import pandas as pd
import numpy as np
from exceptions import DataCleaningError

allowed_strategies = ["median", "mean", "mode"]


def auto_clean(df, drop_duplicates=True, fill_na_strategy="median"):
    if fill_na_strategy not in allowed_strategies:
        raise DataCleaningError(
            f"Invalid fill_na_strategy: '{fill_na_strategy}'. Must be one of {allowed_strategies}"
        )
    if df is None or df.empty:
        raise DataCleaningError("Cannot clean an empty or uninitialized DataFrame.")

    try:
        if drop_duplicates:
            df = df.drop_duplicates()
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

        num_cols = df.select_dtypes(include=[np.number]).columns
        if fill_na_strategy in ["median", "mean"]:
            fill_val = getattr(df[num_cols], fill_na_strategy)()
            df[num_cols] = df[num_cols].fillna(fill_val)
        elif fill_na_strategy == "mode":
            for col in df.columns:
                df[col] = df[col].fillna(df[col].mode()[0])

        return df
    except Exception as e:
        raise DataCleaningError(f"Error during auto-cleaning: {str(e)}") from e


def encode_categorical(df, max_onehot_cardinality=5):
    if df is None or df.empty:
        raise DataCleaningError("Cannot clean an empty or uninitialized DataFrame.")

    try:
        cat_cols = df.select_dtypes(include=["object", "category", "str"]).columns

        for col in cat_cols:
            if df[col].nunique() <= max_onehot_cardinality:
                df = pd.get_dummies(df, columns=[col], drop_first=True)
            else:
                df[f"{col}_encoded"] = df[col].astype("category").cat.codes
        return df

    except Exception as e:
        raise DataCleaningError(f"Error during auto-cleaning: {str(e)}") from e
