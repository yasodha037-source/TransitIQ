
import os
import pandas as pd

folder = "data/mtc-bus"

print("=" * 50)
print("TRANSITIQ - DATASET INSPECTION")
print("=" * 50)

for file in os.listdir(folder):
    if file.endswith(".txt"):
        path = os.path.join(folder, file)

        df = pd.read_csv(path)

        print("\nFile:", file)
        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("Column Names:", df.columns.tolist())

        print("\nFirst 3 Records:")
        print(df.head(3).to_string(index=False))

print("\nDATASET INSPECTION COMPLETED!")
