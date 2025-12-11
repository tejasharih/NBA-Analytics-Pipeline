import pandas as pd

def add_advanced_metrics(df: pd.DataFrame) -> pd.DataFrame:
    result = df.copy()

    if {"points", "fga", "fta"}.issubset(result.columns):
        denom = 2 * (result["fga"] + 0.44 * result["fta"])
        result["ts_percent"] = result["points"] / denom.replace(0, pd.NA)

    if {"fga", "fta", "tov", "minutes"}.issubset(result.columns):
        denom = result["fga"] + 0.44 * result["fta"] + result["tov"]
        result["usg_proxy"] = denom / result["minutes"].replace(0, pd.NA)

    return result
