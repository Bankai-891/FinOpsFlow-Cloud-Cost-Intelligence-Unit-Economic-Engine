import re
import io
import pandas as pd
from data_inspection import cost_usage,finops_data

def data_cleaning():
    finops_data.drop(columns=["AvailabilityZone","BillingAccountId","CommitmentDiscountStatus","ChargeDescription",
                              "ChargeFrequency","BillingPeriodStart","ContractedCost","ContractedUnitPrice","EffectiveCost",
                              "SkuId","SkuPriceId","SubAccountId","SubAccountName","CommitmentDiscountCategory",
                   "CommitmentDiscountId","CommitmentDiscountName","Id","CommitmentDiscountType","Tags","RegionId","ResourceId"],inplace=True)
    
    colomn_list = ["BilledCost","BillingAccountName","BillingCurrency","BillingPeriodEnd",
                   "ChargeCategory","ChargeClass","ChargePeriodEnd","ChargePeriodStart","ConsumedQuantity","ConsumedUnit",
                   "InvoiceIssuerName","ListCost","ListUnitPrice","PricingCategory",
                   "PricingQuantity","PricingUnit","ProviderName","PublisherName","RegionName","ResourceName","ResourceType",
                   "ServiceCategory","ServiceName"]
    finops_data.sort_values(by=colomn_list, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)

    column_list1 =["date","team","service","region","resource_id","environment","instance_type","usage_amount","unit_cost","cost","month"]
    cost_usage.sort_values(by=column_list1, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)
    finops_data.fillna("Null")
    finops_data.to_csv("./FinOps/data/Processed/finops_cleaned.csv")
    
    
    # with open("./FinOps/data/raw/finops_data.csv", "r") as infile, open("finops_cleaned.csv", "w") as outfile:
    #     for line in infile:
    #         # Replaces two or more consecutive commas with a single comma
    #         clean_line = re.sub(r",+", ",", line)
    #         outfile.write(clean_line)


    # with open("Finops/data/raw/cost_usage.csv", "r") as infile, open("cost_usage_cleaned.csv", "w") as outfile:
    #     for line in infile:
    #         # Replaces two or more consecutive commas with a single comma
    #         clean_line = re.sub(r",+", ",", line)
    #         outfile.write(clean_line)
    # Remove extra consecutive commas from finops_data.csv

    with open("./FinOps/data/raw/finops_data.csv", "r", encoding="utf-8") as infile:
        content = infile.read()

        clean_content = re.sub(r",{2,}", ",", content)

    with open("./FinOps/data/raw/finops_data.csv", "w", encoding="utf-8") as outfile:
        outfile.write(clean_content)


    # Remove extra consecutive commas from cost_usage.csv

    with open("./FinOps/data/raw/cost_usage.csv", "r", encoding="utf-8") as infile:
        content = infile.read()

        clean_content = re.sub(r",{2,}", ",", content)

    with open("./FinOps/data/raw/cost_usage.csv", "w", encoding="utf-8") as outfile:
        outfile.write(clean_content)


data_cleaning()