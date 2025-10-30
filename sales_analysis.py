# Sales and Customer Data Analysis Project
# Author: Vaishh

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load Dataset
file_path = 'sale_data.csv'   # change name if your file is different
df = pd.read_csv(file_path, encoding='latin1')

# Step 2: Explore Data
print("First 5 rows:\n", df.head())
print("\nColumns:", df.columns)
print("\nMissing values:\n", df.isnull().sum())

# Step 3: Data Cleaning
df = df.dropna()
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'])
elif 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])

# Step 4: Add Total column
if 'Sales' in df.columns:
    df['Total'] = df['Sales']
elif 'Quantity' in df.columns and 'Price' in df.columns:
    df['Total'] = df['Quantity'] * df['Price']

# Step 5: Key Insights
print("\nTotal Sales:", df['Total'].sum())

top_customers = df.groupby('Customer Name')['Total'].sum().sort_values(ascending=False).head(5)
print("\nTop 5 Customers:\n", top_customers)

monthly_sales = df.groupby(df['Order Date'].dt.to_period('M'))['Total'].sum()
print("\nMonthly Sales:\n", monthly_sales)

# Step 6: Visualization
monthly_sales.plot(kind='bar', figsize=(8,4), title='Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales Amount')
plt.tight_layout()
plt.show()

top_customers.plot(kind='barh', color='skyblue', title='Top 5 Customers')
plt.xlabel('Sales')
plt.tight_layout()
plt.show()
