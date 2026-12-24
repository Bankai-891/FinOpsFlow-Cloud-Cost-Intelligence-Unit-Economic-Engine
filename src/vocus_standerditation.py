
import pandas as pd

# Read cleaned datasets
aws_data = pd.read_csv(
    "./FinOps/data/Processed/cost_usage_cleaned.csv"
)

finops_data = pd.read_csv(
    "./FinOps/data/Processed/finops_cleaned.csv"
)


# Reusable standardization function
def standardize_data(data, column_mapping):

    # Rename columns into FOCUS format
    data = data.rename(columns=column_mapping)

    return data


# Column mapping for custom cost usage dataset
aws_mapping = {
    "service": "ServiceName",
    "region": "RegionName",
    "resource_id": "ResourceId",
    "usage_amount": "ConsumedQuantity",
    "cost": "BilledCost"
}


# Standardize custom dataset
aws_data = standardize_data(
    aws_data,
    aws_mapping
)


# Preserve the existing FOCUS-style dataset
# It already contains many standardized column names.
finops_data = standardize_data(
    finops_data,
    {}
)


# Combine both datasets
focus_data = pd.concat(
    [aws_data, finops_data],
    ignore_index=True,
    sort=False
)


# Save standardized dataset
focus_data.to_csv(
    "cloud_costs_focus.csv",
    index=False
)


# Display results
print("Standardization completed!")

print("Total rows:", len(focus_data))

print("\nFinal columns:")
print(focus_data.columns.tolist())

print("\nFirst 5 records:")
print(focus_data.head())
