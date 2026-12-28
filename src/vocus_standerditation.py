import pandas as pd

# FOCUS_COLUMNS = [
#     "Provider",
#     "BillingAccountId",
#     "BillingAccountName",
#     "BillingCurrency",
#     "BillingPeriodStart",
#     "BillingPeriodEnd",
#     "ChargePeriodStart",
#     "ChargePeriodEnd",
#     "BilledCost",
#     "EffectiveCost",
#     "ConsumedQuantity",
#     "ConsumedUnit",
#     "Region",
#     "ResourceId",
#     "ResourceName",
#     "ServiceName",
#     "ServiceCategory",
#     "ChargeCategory",
#     "ChargeDescription",
#     "InvoiceIssuer",
#     "Publisher"
# ]


def standardize_dataset(data, provider):
    
    # data = data.copy()

    # data.columns = data.columns.astype(str).str.strip()

    # Your existing FOCUS column mapping
    FOCUS_COLUMNS = [
        "date",
        "year",
        "month",
        "day",
        "day_of_week",
        "is_month_start",
        "is_month_end",
        "cloud_provider",
        "environment",
        "business_unit",
        "department",
        "cost_center",
        "region",
        "service",
        "resource_type",
        "usage_quantity",
        "usage_unit",
        "list_cost",
        "savings_plan_coverage_pct",
        "reserved_instance_coverage_pct",
        "discount_rate_pct",
        "discount_amount",
        "net_cost",
        "on_demand_cost",
        "reserved_savings",
        "savings_plan_savings",
        "spot_savings",
        "amortized_cost",
        "forecast_monthly_cost",
        "budget_amount",
        "budget_utilization_pct",
        "budget_status",
        "cost_variance_7d_pct",
        "cost_variance_30d_pct",
        "anomaly_score",
        "is_anomaly",
        "currency"

    
    ]

    # Keep your column_mapping dictionary here
    column_mapping = { "BillingAccountId": ["BillingAccountId",],
                        "BillingAccountName": ["BillingAccountName"],
                        "BillingCurrency": ["BillingCurrency","currency"],
                        "BillingPeriodStart": ["BillingPeriodStart"],
                        "BillingPeriodEnd": ["BillingPeriodEnd"],
                        "ChargePeriodStart": ["ChargePeriodStart"],
                        "ChargePeriodEnd": ["ChargePeriodEnd"],
                        "BilledCost": ["BilledCost","cost"],
                        "EffectiveCost": ["EffectiveCost"],
                        "ConsumedQuantity": ["ConsumedQuantity"],
                        "ConsumedUnit": ["ConsumedUnit"],
                        "Region": ["Region","region"],
                        "ResourceId": ["ResourceId","resource_id"],
                        "ResourceName": ["ResourceName"],
                        "ServiceName": ["ServiceName","service"],
                        "ServiceCategory": ["ServiceCategory"],
                        "ChargeCategory": ["ChargeCategory"],
                        "ChargeDescription": ["ChargeDescription"],
                        "InvoiceIssuer": ["InvoiceIssuer"],
                        "Publisher": ["Publisher", "Provider","cloud_provider"],
                        
    }


    # Create standardized columns
    for focus_column in FOCUS_COLUMNS:

        if focus_column in column_mapping:

            for source_column in column_mapping[focus_column]:

                if source_column in data.columns:
                    data[focus_column] = data[source_column]
                    break

            else:
                if focus_column not in data.columns:
                    data[focus_column] = pd.NA

        elif focus_column not in data.columns:
            data[focus_column] = pd.NA

    # Add provider name
    data["Provider"] = provider
    # Return original columns + standardized columns
    return data



aws_data = pd.read_csv("./FinOps/data/Processed/finops_cleaned.csv")

azure_data = pd.read_csv("./FinOps/data/Processed/azure_cleaned.csv")

aws_standardized = standardize_dataset(aws_data, "AWS")

azure_standardized = standardize_dataset(azure_data, "Azure")

final_data = pd.concat(
    [aws_standardized, azure_standardized],
    ignore_index=True
)


final_data = pd.concat(
    [aws_standardized, azure_standardized],
    ignore_index=True,
    sort=False
)
final_data.to_csv(
    "./FinOps/data/Processed/focus_standardized.csv",
    index=False,
    na_rep="NULL")
print("FOCUS standardization completed!")
# print(final_data.columns.to_list())

print("AWS original columns:")
print(azure_data.columns.tolist())

print("AWS standardized columns:")
print(azure_standardized.columns.tolist())

