import pandas as pd

dataset = pd.read_csv(
    "evaluation/golden_dataset.csv"
)

print(dataset.head())