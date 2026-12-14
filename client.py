import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "http://127.0.0.1:8000/countries"
BASE_DIR = Path(__file__).parent


def fetch_countries():
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()
    return response.json()


def plot_population_vs_area(df, output_path):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df["population"], df["area"], color="teal", edgecolors="black")

    for _, row in df.iterrows():
        ax.annotate(row["country_name"], (row["population"], row["area"]),
                    fontsize=7, xytext=(4, 4), textcoords="offset points")

    ax.set_title("Population vs Area of the First 20 Countries")
    ax.set_xlabel("Population")
    ax.set_ylabel("Area (sq. km)")
    ax.grid(True, linestyle="--", alpha=0.6)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    plt.close(fig)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        records = fetch_countries()
    except requests.ConnectionError:
        print(f"Could not reach the API at {API_URL}.")
        print("Start it first in another terminal: uvicorn api:app --port 8000")
        sys.exit(1)

    df = pd.DataFrame(records)
    print(df.to_string(index=False))

    csv_path = BASE_DIR / "exported_countries.csv"
    df.to_csv(csv_path, index=False)
    print(f"\nExported {len(df)} rows to {csv_path}")

    png_path = BASE_DIR / "population_vs_area.png"
    plot_population_vs_area(df, png_path)
    print(f"Saved scatter plot to {png_path}")


if __name__ == "__main__":
    main()
