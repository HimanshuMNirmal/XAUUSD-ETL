import pandas as pd
import os

def export_metrics(df):
    os.makedirs("exports",exist_ok=True)
    df.to_csv(
        "exports/gold_metrics.csv",
        index=False
    )