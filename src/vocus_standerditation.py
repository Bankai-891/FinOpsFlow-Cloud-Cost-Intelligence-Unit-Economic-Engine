
import pandas as pd

# Step 1: Read both cleaned CSV files
cost_usage = pd.read_csv("./FinOps/data/Processed/cost_usage_cleaned.csv")
finops_data = pd.read_csv("./FinOps/data/Processed/finops_cleaned.csv")


# Step 2: Rename cost_usage columns into FOCUS-style names
cost_usage.rename(columns={
    "date": "ChargePeriodStart",
    "service": "ServiceName",
    "region": "RegionName",
    "resource_id": "ResourceId",
    "usage_amount": "ConsumedQuantity",
    "cost": "BilledCost"
}, inplace=True)


# Step 3: Get the common column names
focus_columns = list(finops_data.columns)

# Add any mapped columns that are not already present
for column in cost_usage.columns:
    if column not in focus_columns:
        focus_columns.append(column)


# Step 4: Make both files use the same columns
cost_usage = cost_usage.reindex(columns=focus_columns)
finops_data = finops_data.reindex(columns=focus_columns)


# Step 5: Combine both datasets
combined_data = pd.concat(
    [cost_usage, finops_data],
    ignore_index=True
)


# Step 6: Save the combined file
combined_data.to_csv(
    "./FinOps/data/Processed/Focus_standardation.csv",
    index=False
)


# Step 7: Display the result
print("FOCUS standardization completed!")
print("Total rows:", len(combined_data))
print("Total columns:", len(combined_data.columns))
print("Combined file saved successfully!")
print(combined_data.head())
