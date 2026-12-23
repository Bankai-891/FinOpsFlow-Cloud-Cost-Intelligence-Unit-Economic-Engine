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
    "fin_availibility":"AvailabilityZone",
    "fin_billcost":"BilledCost",
    "fin_billaccount":"BillingAccountName",
    "fin_billingcurrency":"BillingCurrency",
    "fin_billingperiod":"BillingPeriodEnd",
    "fin_chargecategory":"ChargeCategory",
    "fin_chargeclass":"ChargeClass",
    "fin_chargeperiodend":"ChargePeriodEnd",
    "fin_chargeperiodstart":"ChargePeriodStart",
    "fin_commitmentdiscountcategory":"CommitmentDiscountCategory",
    "fin_commitmentdiscountid":"CommitmentDiscountId",
    "fin_commitmentdiscountname":"CommitmentDiscountName",
    "fin_commitmentdiscounttype":"CommitmentDiscountType",
    "fin_consumedquality":"ConsumedQuantity",
    "fin_consumedunit":"ConsumedUnit",
    "fin_contractedcost":"ContractedCost",
    "fin_contractedunitprice":"ContractedUnitPrice",
    "fin_effectivecost":"EffectiveCost",
    "fin_invoiceissuename":"InvoiceIssuerName",
    "fin_listcost":"ListCost",
    "fin_listunitprice":"ListUnitPrice",
    "fin_pricecategory":"PricingCategory",
    "fin_pricingquality":"PricingQuantity",
    "fin_pricingunit":"PricingUnit",
    "fin_providename":"ProviderName",
    "fin_publishername":"PublisherName",
    "fin_regionid":"RegionId",
    "fin_regionName":"RegionName",
    "fin_resourced":"ResourceId",
    "fin_resourcedName":"ResourceName",
    "fin_ResourceType":"ResourceType",
    "fin_Servicecategory":"ServiceCategory",
    "fin_id":"Id",
    "fin_Servicename":"ServiceName",
    "fin_skuid":"SkuId",
    "fin_Skupriceid":"SkuPriceId",
    "fin_subaccuntid":"SubAccountId",
    "fin_SubaccountName":"SubAccountName",
    "fin_Tags":"Tags"
}

def standardize_dataset(file_name, mapping, provider):
    
    file_path = PROCESSED_DIR / file_name
    df = pd.read_csv(file_path)

    # Check that mapped source columns exist
    missing = [
        col for col in mapping
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing source columns in {file_name}: {missing}"
        )

    # Rename source columns to FOCUS names
    df = df.rename(columns=mapping)

    # Add provider information
    df["ProviderName"] = provider

    return df


def normalize():

    aws_data = standardize_dataset(
        "cost_usage_cleaned.csv",
        COST_USAGE_MAPPING,
        "AWS"
    )

    azure_data = standardize_dataset(
        "finops_data_cleaned.csv",
        FINOPS_MAPPING,
        "Azure"
    )

    # Combine standardized datasets
    focus_data = pd.concat(
        [aws_data, azure_data],
        ignore_index=True,
        sort=False
    )

    # Save combined dataset
    focus_data.to_csv(OUTPUT_FILE, index=False)

    print("FOCUS standardization completed!")
    print("Total records:", len(focus_data))
    print("Total columns:", len(focus_data.columns))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    normalize()
    
