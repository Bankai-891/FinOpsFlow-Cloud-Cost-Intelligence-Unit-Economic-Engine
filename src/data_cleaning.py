import re
import io
import pandas as pd
from data_inspection import azure,finops_data

def data_cleaning():
    finops_data.drop(columns=["CommitmentDiscountStatus","ChargeDescription",
                              "ChargeFrequency","BillingPeriodStart","ContractedCost","ContractedUnitPrice","EffectiveCost",
                              "SubAccountId","SubAccountName","CommitmentDiscountCategory",
                   "CommitmentDiscountId","CommitmentDiscountName","Id","CommitmentDiscountType","RegionId","ResourceId"],inplace=True)
    
    colomn_list = ["AvailabilityZone","BillingAccountId","BilledCost","BillingAccountName","BillingCurrency","BillingPeriodEnd",
                   "ChargeCategory","SkuId","SkuPriceId","ChargeClass","ChargePeriodEnd","ChargePeriodStart","ConsumedQuantity","ConsumedUnit",
                   "InvoiceIssuerName","ListCost","ListUnitPrice","PricingCategory",
                   "PricingQuantity","PricingUnit","ProviderName","PublisherName","RegionName","ResourceName","ResourceType",
                   "ServiceCategory","ServiceName","Tags"]
    finops_data.sort_values(by=colomn_list, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)
    azure.drop(columns=["account_id","project_id","tags"],inplace=True)
    column_list1 =["date","year","month","day","day_of_week","is_month_start","is_month_end","cloud_provider","environment","business_unit","department","cost_center","region","service","resource_type","usage_quantity","usage_unit","list_cost","savings_plan_coverage_pct","reserved_instance_coverage_pct","discount_rate_pct","discount_amount","net_cost","on_demand_cost","reserved_savings","savings_plan_savings","spot_savings","amortized_cost","forecast_monthly_cost","budget_amount","budget_utilization_pct","budget_status","cost_variance_7d_pct","cost_variance_30d_pct","anomaly_score","is_anomaly","currency"]
    azure.sort_values(by=column_list1, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)
    finops_data.fillna("Null")
    finops_data.to_csv("./FinOps/data/Processed/finops_cleaned.csv")
    
    azure.to_csv("./FinOps/data/Processed/azure_cleaned.csv")
    with open("./FinOps/data/raw/finops_data.csv", "r", encoding="utf-8") as infile:
        content = infile.read()

        clean_content = re.sub(r",{2,}", ",", content)

    with open("./FinOps/data/raw/finops_data.csv", "w", encoding="utf-8") as outfile:
        outfile.write(clean_content)



    with open("./FinOps/data/Processed/azure_cleaned.csv", "r", encoding="utf-8") as infile:
        content = infile.read()

        clean_content = re.sub(r",{2,}", ",", content)

    with open("./FinOps/data/Processed/azure_cleaned.csv", "w", encoding="utf-8") as outfile:
        outfile.write(clean_content)


data_cleaning()