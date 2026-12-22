import pandas as pd
from pathlib import Path

based_dir=Path("finops_cleaned.csv").resolve().parent[1]
processed_dir= based_dir/"data"/"Processed"
COST_USAGE_MAPPING = {
    # "Your AWS cost column": "BilledCost",
    cost_usage :"usage_amount",
    unit_cost :"unit_cost",
    # "Your AWS currency column": "BillingCurrency",
    # Add the remaining mappings
}

FINOPS_MAPPING = {
    # "Your Azure cost column": "BilledCost",
    # "Your Azure currency column": "BillingCurrency",
    # Add the remaining mappings
}


