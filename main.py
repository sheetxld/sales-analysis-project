import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("visualizations", exist_ok=True)

try:
    df = pd.read_csv("C:/Users/Sheetal/Desktop/sales-analysis-project/sales_data (1).csv")
    print("✅ Data loaded successfully")
except FileNotFoundError:
    print("❌ File not found. Check path!")
    exit()


if df.empty:
    print("❌ Dataset is empty")
    exit()


print("\n--- Data Preview ---")
print(df.head())

print("\n--- Data Info ---")
print(df.info())

print("\n--- Missing Values ---")
print(df.isnull().sum())


df = df.drop_duplicates()
df = df.dropna()


if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month


print("\n--- Analysis ---")

if 'Sales' in df.columns:
    total_sales = df['Total_Sales'].sum()
    avg_sales = df['Total_Sales'].mean()
    max_sales = df['Total_Sales'].max()

    print("Total Sales:", total_sales)
    print("Average Sales:", avg_sales)
    print("Max Sale:", max_sales)
else:
    print("❌ 'Sales' column not found")


if 'Product' in df.columns:
    product_sales = df.groupby('Product')['Total_Sales'].sum()
    print("\nSales by Category:\n", product_sales)

    product_sales.plot(kind='bar')
    plt.title("Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Total_Sales")
    plt.tight_layout()
    plt.savefig("visualizations/product_sales.png")
    plt.show()


if 'Month' in df.columns:
    monthly_sales = df.groupby('Month')['Total_Sales'].sum()

    
    monthly_sales.plot(kind='line', marker='o')
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total_Sales")
    plt.tight_layout()
    plt.savefig("visualizations/sales_trend.png")
    plt.show()

print("\n✅ Analysis Completed Successfully!")
df.columns = df.columns.str.strip()
print(df.columns)