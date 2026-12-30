import pandas as pd
finops_data =pd.read_csv("./FinOps/data/raw/finops_data.csv")
azure1= pd.read_csv("./FinOps/data/raw/azure1.csv")
azure2 = pd.read_csv("./FinOps/data/raw/azure2.csv")
azure3 = pd.read_csv("./FinOps/data/raw/azure3.csv")

combined_azure = pd.concat([azure1,azure2,azure3], ignore_index=True)

combined_azure.to_csv('./FinOps/data/Processed/azure.csv', index=False)

print("Successfully combined 3 files!")
azure_file =pd.read_csv("./FinOps/data/Processed/azure.csv")


def inspection():
    
    print("=="*25,"Inspection","=="*25)
    print("Shape:\n")
    coloumn = azure_file.shape
    print("Row:",coloumn[0],"coloumn:",coloumn[1])
    coloumn1 = finops_data.shape
    print("Row:",coloumn1[0],"coloumn:",coloumn1[1])

    print("Data Types:")
    print("\n Azure data type:")
    Dt_cu =azure_file.dtypes
    print(Dt_cu)

    print("\nFinops data type:")
    Dt_fo =finops_data.dtypes
    print(Dt_fo)
    
    print("Remove duplicates:")
    remove_duplicates =azure_file.drop_duplicates().sum()
    remove_duplicates1 =finops_data.drop_duplicates().sum()
    print("Azure :",remove_duplicates ,"\nFinops data :",remove_duplicates1)
    
    print("cost azure :")
    print(finops_data.isnull().sum())
    print(azure_file.isnull().sum())
    
    
    
inspection()
print(azure_file.columns.to_list())