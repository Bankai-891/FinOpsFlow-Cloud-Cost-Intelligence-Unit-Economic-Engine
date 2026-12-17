import re
import io
import pandas as pd
from data_inspection import cost_usage,finops_data

finops_data.drop(columns=["BillingAccountId","CommitmentDiscountStatus","ChargeDescription","ChargeFrequency","BillingPeriodStart"],inplace=True)
colomn_list = ["AvailabilityZone","BilledCost","BillingAccountName","BillingCurrency","BillingPeriodEnd","ChargeCategory","ChargeClass","ChargePeriodEnd","ChargePeriodStart","CommitmentDiscountCategory","CommitmentDiscountId","CommitmentDiscountName","CommitmentDiscountStatus","CommitmentDiscountType","ConsumedQuantity","ConsumedUnit","ContractedCost","ContractedUnitPrice","EffectiveCost","InvoiceIssuerName","ListCost","ListUnitPrice","PricingCategory","PricingQuantity","PricingUnit","ProviderName","PublisherName","RegionId","RegionName","ResourceId","ResourceName","ResourceType","ServiceCategory","Id","ServiceName","SkuId","SkuPriceId","SubAccountId","SubAccountName","Tags"]
finops_data.sort_values(by=colomn_list, axis=0, ascending=True ,inplace=False ,kind='quicksort',na_position='last',ignore_index=False,key=None)



with open("finops_data.csv", "r") as infile, open("fixed.csv", "w") as outfile:
    for line in infile:
        # Replaces two or more consecutive commas with a single comma
        clean_line = re.sub(r",+", ",", line)
        outfile.write(clean_line)
