import pandas as pd
# FOCUS 1.0 standardization

FOCUS_COLUMNS = [
    "Provider",
    "BillingAccountId",
    "BillingAccountName",
    "BillingCurrency",
    "BillingPeriodStart",
    "BillingPeriodEnd",
    "ChargePeriodStart",
    "ChargePeriodEnd",
    "BilledCost",
    "EffectiveCost",
    "ConsumedQuantity",
    "ConsumedUnit",
    "Region",
    "ResourceId",
    "ResourceName",
    "ServiceName",
    "ServiceCategory",
    "ChargeCategory",
    "ChargeDescription",
    "InvoiceIssuer",
    "Publisher"
]


def standardize_dataset(data, provider):

    # Work on a copy of the original dataset
    data = data.copy()

    # Remove unwanted spaces from column names
    data.columns = data.columns.astype(str).str.strip()

    # Common AWS and Azure column mappings
    column_mapping = {

        "BillingAccountId": [
            "BillingAccountId",
            "bill/PayerAccountId",
            "SubscriptionId",
            "billingAccountId"
        ],

        "BillingAccountName": [
            "BillingAccountName",
            "SubscriptionName",
            "billingAccountName"
        ],

        "BillingCurrency": [
            "BillingCurrency",
            "Currency",
            "currencyCode"
        ],

        "BillingPeriodStart": [
            "BillingPeriodStart",
            "billingPeriodStartDate"
        ],

        "BillingPeriodEnd": [
            "BillingPeriodEnd",
            "billingPeriodEndDate"
        ],

        "ChargePeriodStart": [
            "ChargePeriodStart",
            "UsageStartDate",
            "Date",
            "date"
        ],

        "ChargePeriodEnd": [
            "ChargePeriodEnd",
            "UsageEndDate"
        ],

        "BilledCost": [
            "BilledCost"
        ],

        "EffectiveCost": [
            "EffectiveCost"
        ],

        "ConsumedQuantity": [
            "ConsumedQuantity",
            "UsageAmount",
            "Quantity"
        ],

        "ConsumedUnit": [
            "ConsumedUnit",
            "UsageUnit",
            "Unit"
        ],

        "Region": [
            "RegionName",
            "Region",
            "region",
            "AvailabilityZone"
        ],

        "ResourceId": [
            "ResourceId",
            "ResourceID",
            "resourceId"
        ],

        "ResourceName": [
            "ResourceName",
            "ResourceGroup",
            "resourceName"
        ],

        "ServiceName": [
            "ServiceName",
            "ProductName",
            "Service",
            "MeterCategory"
        ],

        "ServiceCategory": [
            "ServiceCategory",
            "ServiceCategoryName"
        ],

        "ChargeCategory": [
            "ChargeCategory"
        ],

        "ChargeDescription": [
            "ChargeDescription",
            "Description",
            "ItemDescription"
        ],

        "InvoiceIssuer": [
            "InvoiceIssuer"
        ],

        "Publisher": [
            "Publisher",
            "Provider"
        ]
    }

    # Create standardized columns
    for focus_column in FOCUS_COLUMNS:

        if focus_column in column_mapping:

            for source_column in column_mapping[focus_column]:

                if source_column in data.columns:
                    data[focus_column] = data[source_column]
                    break

            else:
                data[focus_column] = pd.NA

        elif focus_column not in data.columns:
            data[focus_column] = pd.NA

    # Add cloud provider name
    data["Provider"] = provider

    # Return standardized dataset
    return data


# Read AWS dataset
aws_data = pd.read_csv("./FinOps/data/Processed/finops_cleaned.csv")

# Read Azure dataset
azure_data = pd.read_csv("./FinOps/data/Processed/cost_usage_cleaned.csv")

# Standardize both datasets
aws_standardized = standardize_dataset(aws_data, "AWS")

azure_standardized = standardize_dataset(azure_data, "Azure")

# Combine both datasets
final_data = pd.concat(
    [aws_standardized, azure_standardized],
    ignore_index=True
)

# Save standardized dataset
final_data.to_csv(
    "./FinOps/data/Processed/focus_standardized.csv",
    index=False,
    na_rep="NULL"
)

print("FOCUS standardization completed!")

