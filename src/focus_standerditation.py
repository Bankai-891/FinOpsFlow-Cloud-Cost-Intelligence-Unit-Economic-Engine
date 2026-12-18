import pandas as pd
from pathlib import Path

based_dir=Path("finops_cleaned.csv").resolve().parent[1]
processed_dir= based_dir/"data"/"Processed"