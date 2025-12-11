from pathlib import Path
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from .train_models import train_all_models

RESULTS_PATH = Path("data/cleaned/model_results.csv")

def evaluate_models(target="points"):
    models, (X_test, y_test) = train_all_models(target=target)

    rows = []
    for name, model in models.items():
        y_pred = model.predict(X_test)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = mean_squared_error(y_test, y_pred, squared=False)
        r2 = r2_score(y_test, y_pred)
        rows.append(
            {"model": name, "mae": mae, "rmse": rmse, "r2": r2}
        )

    results = pd.DataFrame(rows)
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(RESULTS_PATH, index=False)
    return results

if __name__ == "__main__":
    df = evaluate_models()
    print(df)
