from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from code.modeling.model_utils import train_test_split_xy

FEATURES_PATH = Path("data/cleaned/feature_table.csv")
OUTPUT_PATH = Path("visuals/feature_importance.png")

def plot_feature_importance(target="points"):
    df = pd.read_csv(FEATURES_PATH)
    if target not in df.columns:
        raise ValueError(f"Target '{target}' not found in feature table.")

    X_train, X_test, y_train, y_test = train_test_split_xy(df, target)
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    importances = model.feature_importances_
    names = X_train.columns

    order = importances.argsort()[::-1]
    names = names[order]
    importances = importances[order]

    plt.figure(figsize=(8, 6))
    plt.bar(range(len(importances)), importances)
    plt.xticks(range(len(importances)), names, rotation=90)
    plt.tight_layout()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUTPUT_PATH)
    plt.close()

if __name__ == "__main__":
    plot_feature_importance()
    print("Feature importance plot saved to", OUTPUT_PATH)
