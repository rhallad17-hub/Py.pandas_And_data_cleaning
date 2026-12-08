import pandas as pd
df = pd.read_csv(r"C:\Users\nagar\Downloads\MYmessy_customer_sales_data.csv")
print(df.head())

  # Check your original dataset
  # Check dataset information

print(df.info())

# Check missing values

print(df.isnull().sum())

# Check duplicate from all rows.

print(df.duplicated().sum())

# Check number of rows and columns

print(df.shape)

# Check summary statistics

print(df.describe())

# How to clean my  dataset ?
# Remove duplicate rows

df = df.drop_duplicates()

print("Duplicates remaining:", df.duplicated().sum())

# Remove rows where Customer_ID is missing

df = df.dropna(subset=["Customer_ID"])

print(df["Customer_ID"].isnull().sum())

# Clean the Age column { you can see my  earlier dataset contained an age of 250, which is probably incorrect} soo here
# Convert Age to numeric

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# Check invalid ages

print(df[df["Age"] > 100])

print(df[df["Age"] < 18])

# can treat ages below 18 or above 100 as invalid,
# Replace invalid ages with missing values

df.loc[(df["Age"] < 18) | (df["Age"] > 100), "Age"] = pd.NA

# Fill missing ages with median

df["Age"] = df["Age"].fillna(df["Age"].median())

print(df["Age"].describe())

# my dataset contains values such as m, M, F, FEMALE, and male. so i dont want,,,,,,,,,
# Standardize Gender

df["Gender"] = df["Gender"].str.strip().str.upper()

df["Gender"] = df["Gender"].replace({
    "M": "MALE",
    "F": "FEMALE"
})

print(df["Gender"].value_counts())


#  to standardize City
# This converts values such as KOLKATA, kolkata, and Kolkata into the same format.

df["City"] = df["City"].str.strip().str.title()

print(df["City"].value_counts())

#. # Standardize Country

df["Country"] = df["Country"].str.strip().str.title()

print(df["Country"].value_counts())

# Clean date columns
#Your earlier output showed that the date columns were stored as text.
# Convert dates into datetime format

df["Signup_Date"] = pd.to_datetime(
    df["Signup_Date"],
    errors="coerce"
)

df["Last_Purchase_Date"] = pd.to_datetime(
    df["Last_Purchase_Date"],
    errors="coerce"
)

print(df[["Signup_Date", "Last_Purchase_Date"]].dtypes)

# Check Purchase_Amount
#Your earlier output showed a negative purchase amount and an extremely high amount
#Do not delete these values automatically. A negative amount might represent a refund

# Check negative purchase amounts

print(df[df["Purchase_Amount"] < 0])

# Check unusually high purchase amounts

print(df[df["Purchase_Amount"] > 100000])

# FINAL DATA QUALITY CHECK

print("\n========== CLEANED DATA CHECK ==========")

# 1. Check total rows and columns
print("\nRows and Columns:")
print(df.shape)

# 2. Check missing values
print("\nRows and Columns:")
print(df.shape)

# 3. Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# 4. Check data types
print("\nData Types:")
print(df.dtypes)

# 4. Check data types
print("\nData Types:")
print(df.dtypes)

# 6. Check summary statistics
print("\nSummary Statistics:")
print(df.describe())

#Check how many rows are actually in df
#Put this at the bottom of your script and run it:

print("Total rows and columns:", df.shape)
print(df.head(10).to_string())


print(df.to_string(index=False))
print(df[df["Purchase_Amount"] < 0].to_string())
print(df[df["Purchase_Amount"] > 100000].to_string())


df.to_csv(
    r"C:\Users\nagar\Customer_data_cleaning\cleaned_customer_sales_data.csv",
    index=False
)




df.to_excel(
    r"C:\Users\nagar\Customer_data_cleaning\cleaned_customer_sales_data.xlsx",
    index=False
)


df.to_excel(
    r"C:\Users\nagar\Customer_data_cleaning\cleaned_customer_sales_data.xlsx",
    index=False
)

print("Excel file saved successfully!")