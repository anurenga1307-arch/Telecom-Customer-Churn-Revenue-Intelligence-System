USE telecom_churn_db;
--Customer Churn Analysis
SELECT
    Churn,
    COUNT(*) AS Total_Customers
FROM telecom_customers
GROUP BY Churn;

--Overall Churn Rate
SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate_Percentage
FROM telecom_customers;

--Contract Wise Churn Analysis
SELECT
    Contract_Type,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate
FROM telecom_customers
GROUP BY Contract_Type;

--Internet Service Churn Analysis
SELECT
    Internet_Service,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate
FROM telecom_customers
GROUP BY Internet_Service;

--Payment Method Churn Analysis
SELECT
    Payment_Method,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate
FROM telecom_customers
GROUP BY Payment_Method;

--Revenue by Contract Type
SELECT
    Contract_Type,
    ROUND(SUM(Total_Charges_INR), 2) AS Total_Revenue
FROM telecom_customers
GROUP BY Contract_Type
ORDER BY Total_Revenue DESC;

--Revenue by Internet Service
SELECT
    Internet_Service,
    ROUND(SUM(Total_Charges_INR), 2) AS Total_Revenue,
    ROUND(AVG(Monthly_Charges_INR), 2) AS Average_Monthly_Charges
FROM telecom_customers
GROUP BY Internet_Service
ORDER BY Total_Revenue DESC;

--Revenue by Payment Method
SELECT
    Payment_Method,
    ROUND(SUM(Total_Charges_INR), 2) AS Total_Revenue,
    ROUND(AVG(Monthly_Charges_INR), 2) AS Average_Monthly_Charges
FROM telecom_customers
GROUP BY Payment_Method
ORDER BY Total_Revenue DESC;

--Senior Citizen Churn Analysis
SELECT
    Senior_Citizen,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate
FROM telecom_customers
GROUP BY Senior_Citizen;

--Customer Tenure Analysis
SELECT
    Churn,
    ROUND(AVG(Tenure_Months), 2) AS Average_Tenure,
    MIN(Tenure_Months) AS Minimum_Tenure,
    MAX(Tenure_Months) AS Maximum_Tenure
FROM telecom_customers
GROUP BY Churn;

--Monthly Charges by Contract Type
SELECT
    Contract_Type,
    ROUND(AVG(Monthly_Charges_INR), 2) AS Average_Monthly_Charges,
    ROUND(SUM(Monthly_Charges_INR), 2) AS Total_Monthly_Charges
FROM telecom_customers
GROUP BY Contract_Type
ORDER BY Average_Monthly_Charges DESC;

--Overall Business Summary
SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS Active_Customers,
    ROUND(SUM(Total_Charges_INR), 2) AS Total_Historical_Revenue,
    ROUND(AVG(Monthly_Charges_INR), 2) AS Average_Monthly_Charges
FROM telecom_customers;