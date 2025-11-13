import pandas as pd
from validator import clean_data


def test_clean_data_drops_invalid_rows():
    df = pd.DataFrame({"a": [1, -2, None], "b": [3, 4, 5]})
    clean_df, dropped = clean_data(df)
    assert dropped == 2
    assert (clean_df["a"] >= 0).all()
