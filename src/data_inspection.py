import pandas as pd

cost_usage = pd.read_csv("FinOps/data/raw/cost_usage.csv")
finops_data= pd.read_csv("FinOps/data/raw/finops_data.csv")

def inspection():
    
    print("=="*25,"Inspection","=="*25)
    print("Shape:\n")
    coloumn = cost_usage.shape
    print("Row:",coloumn[0],"coloumn:",coloumn[1])
    coloumn1 = finops_data.shape
    print("Row:",coloumn1[0],"coloumn:",coloumn1[1])

    print("Data Types:")
    print("\ncost usage data type:")
    Dt_cu =cost_usage.dtypes
    print(Dt_cu)

    print("\nFinops data type:")
    Dt_fo =finops_data.dtypes
    print(Dt_fo)
    
    print("Remove duplicates:")
    remove_duplicates =cost_usage.drop_duplicates().sum()
    remove_duplicates1 =finops_data.drop_duplicates().sum()
    print("Cost Usage :",remove_duplicates ,"\nFinops data :",remove_duplicates1)
    
    print("cost usage :")
    print(cost_usage.isnull().sum())
    
    print(finops_data.isnull().sum())
    
    
inspection()