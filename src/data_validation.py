
import pandas as pd

# Load standardized dataset
data = pd.read_csv(
    "./FinOps/data/Processed/focus_standardized.csv"
)


def validate_data(data):

    print("\n========== FOCUS DATA VALIDATION ==========")

    # 1. Dataset information
    print("\n1. Dataset Information")
    print("Rows:", data.shape[0])
    print("Columns:", data.shape[1])

    # 2. Check required FOCUS columns
    required_columns = [
        "ProviderName",
        "ServiceName",
        "BilledCost",
        "BillingCurrency",
        "ChargePeriodStart",
        "ChargePeriodEnd"
    ]

    print("\n2. Required Column Validation")

    for column in required_columns:
        if column in data.columns:
            print(column, ": Present")
        else:
            print(column, ": Missing")

    # 3. Check missing values
    print("\n3. Missing Values")
    print(data.isnull().sum())

    # 4. Check duplicate records
    print("\n4. Duplicate Records")
    print("Duplicates:", data.duplicated().sum())

    # 5. Check data types
    print("\n5. Data Types")
    print(data.dtypes)

    # 6. Validate cost values
    print("\n6. Cost Validation")

    if "BilledCost" in data.columns:

        data["BilledCost"] = pd.to_numeric(
            data["BilledCost"],
            errors="coerce"
        )

        print(
            "Invalid cost values:",
            data["BilledCost"].isnull().sum()
        )

        print(
            "Negative cost values:",
            (data["BilledCost"] < 0).sum()
        )

    # 7. Validate provider names
    print("\n7. Provider Validation")

    if "ProviderName" in data.columns:
        print(data["ProviderName"].value_counts(dropna=False))

    # 8. Final summary
    print("\n========== VALIDATION COMPLETED ==========")


if __name__ == "__main__":
    validate_data(data)
