import re
import io
import pandas as pd
from data_inspection import cost_usage,finops_data

def data_cleaning():
    finops_data.drop(columns=["BillingAccountId","CommitmentDiscountStatus","ChargeDescription","ChargeFrequency","BillingPeriodStart"],inplace=True)
    colomn_list = ["AvailabilityZone","BilledCost","BillingAccountName","BillingCurrency","BillingPeriodEnd","ChargeCategory","ChargeClass","ChargePeriodEnd","ChargePeriodStart","CommitmentDiscountCategory","CommitmentDiscountId","CommitmentDiscountName","CommitmentDiscountType","ConsumedQuantity","ConsumedUnit","ContractedCost","ContractedUnitPrice","EffectiveCost","InvoiceIssuerName","ListCost","ListUnitPrice","PricingCategory","PricingQuantity","PricingUnit","ProviderName","PublisherName","RegionId","RegionName","ResourceId","ResourceName","ResourceType","ServiceCategory","Id","ServiceName","SkuId","SkuPriceId","SubAccountId","SubAccountName","Tags"]
    finops_data.sort_values(by=colomn_list, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)

    column_list1 =["date","team","service","region","resource_id","environment","instance_type","usage_amount","unit_cost","cost","month"]
    cost_usage.sort_values(by=column_list1, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)


    with open("Finops/data/raw/finops_data.csv", "r") as infile, open("finops_cleaned.csv", "w") as outfile:
        for line in infile:
            # Replaces two or more consecutive commas with a single comma
            clean_line = re.sub(r",+", ",", line)
            outfile.write(clean_line)

    # cleanfile1 =pd.to_csv("finops_cleaned_data.csv")

    with open("Finops/data/raw/cost_usage.csv", "r") as infile, open("cost_usage_cleaned.csv", "w") as outfile:
        for line in infile:
            # Replaces two or more consecutive commas with a single comma
            clean_line = re.sub(r",+", ",", line)
            outfile.write(clean_line)

    # cleanfile2 =pd.to_csv("cost_usage_cleaned.csv")
data_cleaning()