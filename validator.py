import pandas as pd


def clean_data(df: pd.DataFrame):
    initial_count = len(df)

    # Drop rows with missing values
    df = df.dropna()

    # Drop negative numbers if numeric fields exist
    for col in df.select_dtypes(include="number").columns:
        df = df[df[col] >= 0]

    dropped = initial_count - len(df)
    return df, dropped
