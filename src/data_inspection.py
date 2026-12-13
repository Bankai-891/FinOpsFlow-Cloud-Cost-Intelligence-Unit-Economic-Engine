import pandas as pd

cost_usage = pd.read_csv("FinOps/data/raw/cost_usage.csv")
finops_data= pd.read_csv("FinOps/data/raw/finops_data.csv")

print("Cost Usage Data:")
print(cost_usage.head())
print("\nFinOps Data:")
print(finops_data.head())