import pandas as pd
from data_inspection import cost_usage,finops_data

finops_data.drop(columns=["BillingAccountId","ChargeDescription"],inplace=True)
