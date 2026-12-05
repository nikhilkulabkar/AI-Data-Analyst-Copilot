
import pandas as pd


def get_dataset_summary(df):
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
    }


def get_numeric_summary(df):
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return "No numeric columns available."

    return numeric_df.describe().round(2).to_string()


def get_column_summary(df, column):
    if column not in df.columns:
        return f"Column '{column}' not found."

    return {
        "column": column,
        "dtype": str(df[column].dtype),
        "missing": int(df[column].isnull().sum()),
        "unique_values": int(df[column].nunique()),
        "top_values": df[column].value_counts().head(10).to_dict(),
    }


def get_top_values(df, column, n=5):
    if column not in df.columns:
        return f"Column '{column}' not found."

    return df[column].value_counts().head(n).to_string()


def get_correlations(df):
    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return "At least two numeric columns are required."

    return numeric_df.corr().round(2).to_string()


def get_missing_values(df):
    missing = df.isnull().sum()

    missing = missing[missing > 0]

    if missing.empty:
        return "There are no missing values in the dataset."

    return missing.sort_values(ascending=False).to_string()


def get_column_names(df):
    return list(df.columns)
