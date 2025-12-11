from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from .model_utils import train_test_split_xy

FEATURES_PATH = Path("data/cleaned/feature_table.csv")
MODELS_DIR = Path("data/cleaned/models")
MODELS_DIR.mkdir(parents=True, exist_ok=True)

def train_all_models(target="points"):
    df = pd.read_csv(FEATURES_PATH)
    if target not in df.columns:
        raise ValueError(f"Target column '{target}' not found in feature table.")

    X_train, X_test, y_train, y_test = train_test_split_xy(df, target)

    models = {
        "linear": LinearRegression(),
        "ridge": Ridge(alpha=1.0),
        "random_forest": RandomForestRegressor(n_estimators=200, random_state=42),
        "gradient_boosting": GradientBoostingRegressor(random_state=42),
    }

    fitted = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        fitted[name] = model

    return fitted, (X_test, y_test)

if __name__ == "__main__":
    train_all_models()
    print("Models trained.")
