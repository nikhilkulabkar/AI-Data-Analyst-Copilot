


import pandas as pd


def get_cleaning_report(df):

    report = {
        "total_rows": len(df),
        "duplicate_rows": int(df.duplicated().sum()),
        "total_missing_cells": int(df.isnull().sum().sum()),
        "missing_by_column": df.isnull().sum().to_dict(),
        "columns_with_missing": [
            column
            for column in df.columns
            if df[column].isnull().sum() > 0
        ],
    }

    return report


def remove_duplicates(df):

    cleaned_df = df.drop_duplicates().copy()

    return cleaned_df


def fill_missing_numeric(df, method="mean"):

    cleaned_df = df.copy()

    numeric_columns = cleaned_df.select_dtypes(
        include="number"
    ).columns

    for column in numeric_columns:

        if cleaned_df[column].isnull().any():

            if method == "mean":
                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].mean()
                )

            elif method == "median":
                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].median()
                )

            elif method == "zero":
                cleaned_df[column] = cleaned_df[column].fillna(0)

    return cleaned_df


def fill_missing_categorical(df, method="mode"):

    cleaned_df = df.copy()

    categorical_columns = cleaned_df.select_dtypes(
        include=["object", "category", "string"]
    ).columns

    for column in categorical_columns:

        if cleaned_df[column].isnull().any():

            if method == "mode":

                modes = cleaned_df[column].mode()

                if not modes.empty:
                    cleaned_df[column] = cleaned_df[column].fillna(
                        modes.iloc[0]
                    )

            elif method == "unknown":
                cleaned_df[column] = cleaned_df[column].fillna(
                    "Unknown"
                )

    return cleaned_df


def clean_dataset(df, remove_duplicate_rows=True,
                  numeric_method="mean",
                  categorical_method="mode"):

    cleaned_df = df.copy()

    if remove_duplicate_rows:
        cleaned_df = remove_duplicates(cleaned_df)

    cleaned_df = fill_missing_numeric(
        cleaned_df, method=numeric_method
    )

    cleaned_df = fill_missing_categorical(
        cleaned_df, method=categorical_method
    )

    return cleaned_df


def validate_cleaning(original_df, cleaned_df):

    original_missing = int(
        original_df.isnull().sum().sum()
    )

    cleaned_missing = int(
        cleaned_df.isnull().sum().sum()
    )

    original_duplicates = int(
        original_df.duplicated().sum()
    )

    cleaned_duplicates = int(
        cleaned_df.duplicated().sum()
    )

    validation = {
        "original_missing_values": original_missing,
        "cleaned_missing_values": cleaned_missing,
        "original_duplicates": original_duplicates,
        "cleaned_duplicates": cleaned_duplicates,
        "rows_removed": len(original_df) - len(cleaned_df),
        "missing_values_handled": cleaned_missing <= original_missing,
        "duplicates_handled": cleaned_duplicates <= original_duplicates
    }

    validation["validation_passed"] = (
        validation["missing_values_handled"]
        and validation["duplicates_handled"]
    )

    return validation