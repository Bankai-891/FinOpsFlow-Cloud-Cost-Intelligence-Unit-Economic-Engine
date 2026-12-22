import pandas as pd
from pathlib import Path

BASE_DIR =Path("d:\FinOpsFlow-Cloud-Cost-Intelligence-Unit-Economic-Engine\src\focus_standerditation.py").resolve().parents[1]

PROCESSED_DIR = BASE_DIR / "data" / "Processed"

OUTPUT_FILE = PROCESSED_DIR / "cloud_costs_focus.csv"
COST_USAGE_MAPPING = {
    "date" :"coc_date",    
    "coc_time":"team",
    "coc_service":"service",
    "coc_region":"region",
    "coc_resourceid":"resource_id",
    "coc_environment":"environment",
    "coc_instance":"instance_type",
    "coc_usage_amount":"usage_amount",
    "coc_unit_cost":"unit_cost",
    "coc_cost":"cost",
    "coc_months":"month"
  }

FINOPS_MAPPING = {
    # "Your Azure cost column": "BilledCost",
    # "Your Azure currency column": "BillingCurrency",
    # Add the remaining mappings
}


