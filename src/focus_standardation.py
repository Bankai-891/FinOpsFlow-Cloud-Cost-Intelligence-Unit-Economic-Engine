import pandas as pd
finops =pd.read_csv("./FinOps/data/Processed/finops_cleaned.csv")
azure=pd.read_csv("./FinOps/data/Processed/azure_cleaned.csv")

print("Finops shape:",finops.shape)
print("Azure shape:",azure.shape)


azure=azure[azure["net_cost"].notna()]

print("Azure shape:",azure.shape)

azure = azure.rename(columns={
        "account_id": "BillingAccountId",
        "project_id": "SubAccountId",
        "cloud_provider": "ProviderName",
        "currency": "BillingCurrency",
        "region": "RegionName",
        "service": "ServiceName",
        "resource_type": "ResourceType",
        "usage_quantity": "ConsumedQuantity",
        "usage_unit": "ConsumedUnit",
        "list_cost": "ListCost",
        "net_cost": "BilledCost",
        "amortized_cost": "EffectiveCost",
        "tags":"Tags"
    })
# print(azure.columns.to_list())

azure["ChargePeriodStart"]=pd.to_datetime(azure["date"])
azure["ChargePeriodEnd"] =azure["ChargePeriodStart"] + pd.Timedelta(days=1)
print(azure[["ChargePeriodStart","ChargePeriodEnd","Tags"]].head())



azure["ChargeCategory"] = "Usage"
azure["BillingPeriodStart"]=azure["ChargePeriodStart"].dt.to_period("M").dt.to_timestamp()
azure["BillingPeriodEnd"] =azure["BillingPeriodStart"] + pd.DateOffset(months=1)
print(azure[["ChargeCategory", "BillingPeriodStart", "BillingPeriodEnd"]].head())

azure["ProviderName"] = azure["ProviderName"].replace({"Azure" : "Microsoft","GCP":"Google Cloud"})
azure["ServiceCategory"] = azure["ServiceName"].map({"Compute": "Compute", "Serverless": "Compute", "Container": "Compute",
    "Storage": "Storage", "Database": "Databases",
    "Networking": "Networking", "Analytics": "Analytics"})

azure["ChargeFrequency"] = "Usage-Based"
azure["ContractedCost"] = azure["ListCost"]

print(azure["ServiceCategory"].value_counts(dropna=False))

finops["BillingPeriodStart"] = pd.to_datetime(finops["BillingPeriodStart"], utc=True).dt.tz_localize(None)
finops["BillingPeriodEnd"] = pd.to_datetime(finops["BillingPeriodEnd"], utc=True).dt.tz_localize(None)
finops["ChargePeriodStart"] = pd.to_datetime(finops["ChargePeriodStart"], utc=True).dt.tz_localize(None)
finops["ChargePeriodEnd"] = pd.to_datetime(finops["ChargePeriodEnd"], utc=True).dt.tz_localize(None)

final = pd.concat([finops, azure], ignore_index=True)

print(final.shape)
print(final["ProviderName"].value_counts())

# 1. small fixes
final["ChargeFrequency"] = final["ChargeFrequency"].replace("Usage-based", "Usage-Based")
final["ListCost"] = final["ListCost"].fillna(final["BilledCost"])
final["ServiceCategory"] = final["ServiceCategory"].fillna("Other")
final["Tags"] = (final["Tags"].str.strip("{}")
                 .str.replace('": "', "=", regex=False)
                 .str.replace('", "', ";", regex=False)
                 .str.strip('"'))

# 2. the 43 FOCUS columns
columns = """AvailabilityZone BilledCost BillingAccountId BillingAccountName BillingCurrency
BillingPeriodEnd BillingPeriodStart ChargeCategory ChargeClass ChargeDescription ChargeFrequency
ChargePeriodEnd ChargePeriodStart CommitmentDiscountCategory CommitmentDiscountId CommitmentDiscountName
CommitmentDiscountStatus CommitmentDiscountType ConsumedQuantity ConsumedUnit ContractedCost
ContractedUnitPrice EffectiveCost InvoiceIssuerName ListCost ListUnitPrice PricingCategory
PricingQuantity PricingUnit ProviderName PublisherName RegionId RegionName ResourceId ResourceName
ResourceType ServiceCategory ServiceName SkuId SkuPriceId SubAccountId SubAccountName Tags""".split()

# 3. add your 3 extra columns, then keep only these
final = final.rename(columns={"environment": "x_Environment",
                              "department": "x_Department",
                              "cost_center": "x_CostCenter"})
final = final.reindex(columns=columns + ["x_Environment", "x_Department", "x_CostCenter"])

# 4. save
final.to_csv("./FinOps/data/Processed/focus_standardation.csv", index=False)
print(final.shape)