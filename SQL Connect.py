# MySQL Database Connection
# import mysql.connector
# conn = mysql.connector.connect(
#     host="localhost",
#     user="your_mysql_username",
#     password="your_mysql_password",
#     database="telecom_churn_db"
# )
# if conn.is_connected():
#     print("MySQL Database Connected Successfully!")
# conn.close()


# Import Customer Data into MySQL

import mysql.connector
import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "Telecom_Customer_Churn.csv"
df = pd.read_csv(file_path)
print("CSV Loaded Successfully:", len(df))
conn = mysql.connector.connect(
    host="localhost",
    user="your_mysql_username",
    password="your_mysql_password",
    database="telecom_churn_db"
)

cursor = conn.cursor()
columns = [
    "Customer_ID", "Gender", "Senior_Citizen",
    "Tenure_Months", "Phone_Service", "Internet_Service",
    "Contract_Type", "Payment_Method", "Tech_Support",
    "Paperless_Billing", "Monthly_Charges_INR",
    "Total_Charges_INR", "Churn",
    "Estimated_Annual_Revenue_INR"
]
cursor.execute("SELECT COUNT(*) FROM telecom_customers")
existing_count = cursor.fetchone()[0]
if existing_count == 0:
    placeholders = ", ".join(["%s"] * 14)
    column_names = ", ".join(columns)

    query = f"""
        INSERT INTO telecom_customers ({column_names})
        VALUES ({placeholders})
    """
    df["Senior_Citizen"] = df["Senior_Citizen"].map({
    "No": 0,
    "Yes": 1
})

    data = list(df[columns].itertuples(index=False, name=None))
    cursor.executemany(query, data)
    conn.commit()
    print("Records Inserted:", cursor.rowcount)
else:
    print("Table already contains", existing_count, "records.")
cursor.close()
conn.close()

