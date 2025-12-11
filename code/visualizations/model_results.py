from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

RESULTS_PATH = Path("data/cleaned/model_results.csv")
OUTPUT_PATH = Path("visuals/model_accuracy_plot.png")

def plot_model_results():
    df = pd.read_csv(RESULTS_PATH)

    plt.figure(figsize=(6, 4))
    plt.bar(df["model"], df["r2"])
    plt.ylabel("R^2")
    plt.xlabel("Model")
    plt.tight_layout()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUTPUT_PATH)
    plt.close()

if __name__ == "__main__":
    plot_model_results()
    print("Model results plot saved to", OUTPUT_PATH)
