import sys
import pandas as pd


NON_FEATURES = ("Index", "Hogwarts House")

def load_csv(path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(path)
    except (OSError, pd.errors.ParserError, pd.errors.EmptyDataError) as e:
        sys.exit(f"Error: cannot read '{path}': {e}")


def numeric_features(df: pd.DataFrame) -> list[str]:
    numeric_cols: list[str] = []
    for col in df.columns:
        if col not in NON_FEATURES and pd.api.types.is_numeric_dtype(df[col]):
            numeric_cols.append(col)

    return numeric_cols


# if __name__ == "__main__":
#     print(numeric_features(load_csv("datasets/dataset_test.csv")))
