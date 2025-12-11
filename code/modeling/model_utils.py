import pandas as pd
from sklearn.model_selection import train_test_split

def train_test_split_xy(df: pd.DataFrame, target: str, test_size: float = 0.2, random_state: int = 42):
    y = df[target]
    X = df.drop(columns=[target])
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    return X_train, X_test, y_train, y_test
