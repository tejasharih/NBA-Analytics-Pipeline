from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

FEATURES_PATH = Path("data/cleaned/feature_table.csv")
OUTPUT_PATH = Path("visuals/correlation_heatmap.png")

def plot_correlations():
    df = pd.read_csv(FEATURES_PATH)
    corr = df.corr(numeric_only=True)

    plt.figure(figsize=(8, 6))
    plt.imshow(corr, aspect="auto")
    plt.colorbar()
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90)
    plt.yticks(range(len(corr.columns)), corr.columns)
    plt.tight_layout()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUTPUT_PATH)
    plt.close()

if __name__ == "__main__":
    plot_correlations()
    print("Correlation heatmap saved to", OUTPUT_PATH)
