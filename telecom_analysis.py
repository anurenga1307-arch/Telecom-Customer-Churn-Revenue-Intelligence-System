import pandas as pd
from pathlib import Path
file_path = Path(__file__).parent / "Telecom_Customer_Churn.csv"
df = pd.read_csv(file_path)
print("Dataset loaded successfully!")
print("Total rows and columns:",df.shape)
print(df.columns)
print(df.info())
print(df.describe)
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("\nFirst 5 records:")
print(df.head())
print("\nColumn names:")
print(df.columns)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nDuplicate Customer IDs:")
print(df["Customer_ID"].duplicated().sum())
print("\nStatistical Analysis:")
print(df.describe())
print("\nChurn Count:")
print(df["Churn"].value_counts())
print("\nTotal Revenue:")
print(df["Total_Charges_INR"].sum())

# # Customer Churn Analysis

total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
active_customers = (df["Churn"] == "No").sum()
churn_percentage = (churned_customers / total_customers) * 100
print("\n--- CUSTOMER CHURN ANALYSIS ---")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Active Customers:", active_customers)
print("Churn Percentage:", round(churn_percentage, 2), "%")

# # Revenue Analysis

total_revenue = df["Total_Charges_INR"].sum()
average_monthly = df["Monthly_Charges_INR"].mean()
average_total = df["Total_Charges_INR"].mean()
active_revenue = df[df["Churn"] == "No"]["Total_Charges_INR"].sum()
churned_revenue = df[df["Churn"] == "Yes"]["Total_Charges_INR"].sum()
print("\n--- REVENUE ANALYSIS ---")
print("Total Revenue:", round(total_revenue, 2))
print("Average Monthly Charges:", round(average_monthly, 2))
print("Average Total Charges:", round(average_total, 2))
print("Active Customer Revenue:", round(active_revenue, 2))
print("Churned Customer Revenue:", round(churned_revenue, 2))

# # Contract Type Churn Analysis

contract_churn = df.groupby("Contract_Type")["Churn"].value_counts().unstack(fill_value=0)
print("\n--- CONTRACT TYPE ANALYSIS ---")
print(contract_churn)

# # Churn percentage by contract

contract_churn_rate = (
    df.groupby("Contract_Type")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("\n--- CONTRACT WISE CHURN PERCENTAGE ---")
print(contract_churn_rate.round(2))

# # Internet Service Churn Analysis

internet_churn = df.groupby("Internet_Service")["Churn"].value_counts().unstack(fill_value=0)
print("\n--- INTERNET SERVICE ANALYSIS ---")
print(internet_churn)
internet_churn_rate = (
    df.groupby("Internet_Service")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("\n--- INTERNET WISE CHURN PERCENTAGE ---")
print(internet_churn_rate.round(2))

# # Payment Method Churn Analysis

payment_churn = df.groupby("Payment_Method")["Churn"].value_counts().unstack(fill_value=0)
print("\n--- PAYMENT METHOD ANALYSIS ---")
print(payment_churn)
payment_churn_rate = (
    df.groupby("Payment_Method")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)
print("\n--- PAYMENT WISE CHURN PERCENTAGE ---")
print(payment_churn_rate.round(2))

import matplotlib.pyplot as plt

# # Customer Churn Distribution

churn_counts = df["Churn"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    churn_counts,
    labels=churn_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Customer Churn Distribution")
plt.show()

# # Contract Type Churn Chart

contract_churn_rate.plot(
    kind="bar",
    figsize=(8, 5),
    title="Churn Rate by Contract Type"
)

plt.xlabel("Contract Type")
plt.ylabel("Churn Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# # Internet Service Churn Chart

internet_churn_rate.plot(
    kind="bar",
    figsize=(8, 5),
    title="Churn Rate by Internet Service"
)

plt.xlabel("Internet Service")
plt.ylabel("Churn Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# # Payment Method Churn Chart

payment_churn_rate.plot(
    kind="bar",
    figsize=(8, 5),
    title="Churn Rate by Payment Method"
)

plt.xlabel("Payment Method")
plt.ylabel("Churn Percentage")
plt.xticks(rotation=15)
plt.tight_layout()
plt.show()

# # Revenue Comparison Chart

revenue_data = df.groupby("Churn")["Total_Charges_INR"].sum()

plt.figure(figsize=(7, 5))
revenue_data.plot(kind="bar")

plt.title("Revenue by Customer Churn Status")
plt.xlabel("Customer Status")
plt.ylabel("Total Revenue (INR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# # Customer Tenure Analysis

tenure_analysis = df.groupby("Churn")["Tenure_Months"].mean()

print("\nAverage Customer Tenure:")
print(tenure_analysis)

plt.figure(figsize=(7, 5))
tenure_analysis.plot(kind="bar")

plt.title("Average Customer Tenure by Churn Status")
plt.xlabel("Customer Status")
plt.ylabel("Average Tenure (Months)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# # Senior Citizen Churn Analysis

senior_churn = df.groupby("Senior_Citizen")["Churn"].value_counts().unstack(fill_value=0)

print("\nSenior Citizen Churn Analysis:")
print(senior_churn)

senior_churn_rate = df.groupby("Senior_Citizen")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)

print("\nSenior Citizen Churn Rate:")
print(senior_churn_rate)

# # Senior Citizen Churn Rate Chart

plt.figure(figsize=(7, 5))
senior_churn_rate.plot(kind="bar")

plt.title("Churn Rate: Senior vs Non-Senior Customers")
plt.xlabel("Senior Citizen (0 = No, 1 = Yes)")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# # Monthly Charges Analysis

monthly_charges = df.groupby("Churn")["Monthly_Charges_INR"].mean()

print("\nAverage Monthly Charges by Churn Status:")
print(monthly_charges)

plt.figure(figsize=(7, 5))
monthly_charges.plot(kind="bar")

plt.title("Average Monthly Charges by Churn Status")
plt.xlabel("Customer Status")
plt.ylabel("Average Monthly Charges (INR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# # Final Project Summary

print("\n========== TELECOM CUSTOMER CHURN SUMMARY ==========")

print("Total Customers:", len(df))
print("Total Churned Customers:", (df["Churn"] == "Yes").sum())
print("Total Active Customers:", (df["Churn"] == "No").sum())

print("Overall Churn Rate:",
      round((df["Churn"] == "Yes").mean() * 100, 2), "%")

print("Total Historical Charges:",
      round(df["Total_Charges_INR"].sum(), 2))

print("Average Monthly Charges:",
      round(df["Monthly_Charges_INR"].mean(), 2))

print("====================================================")