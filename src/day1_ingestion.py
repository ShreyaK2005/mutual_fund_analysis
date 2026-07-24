import pandas as pd
from pathlib import Path

from pathlib import Path
import pandas as pd

RAW_DIR = Path("../data/raw")

csv_files = list(RAW_DIR.glob("*.csv"))

datasets = {}

for file in csv_files:
    datasets[file.stem] = pd.read_csv(file)

for name, df in datasets.items():
        print("=" * 60)
        print(name)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nHead:")
        print(df.head())

        print("\n")