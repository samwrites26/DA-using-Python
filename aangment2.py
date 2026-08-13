#Q1
import pandas as pd
import numpy as np 
sales_target= pd.Series([15000, 18000, 12000, 22000], index=['Q1', 'Q2', 'Q3', 'Q4'])
print(sales_target)
store_data= {
    'Store_id': [101, 102, 103, 104],
    'Region': ['North', 'South', 'East', 'West'],
    'Revenue': [25000, 18000, 31000, 22000]
}
store_df= pd.DataFrame(store_data)
print(store_df)
print("\nShape of Dataset")
print(store_df.shape)
print("\nIndex and Columns are : ")
print(store_df.index)
print(store_df.columns)
#Q2
df_csv = pd.read_csv("monthly_sales.csv", index_col="Transaction_ID")
df_excel = pd.read_excel("employee_records.xlsx", sheet_name="2026_Staff")
print(df_csv.head())
print(df_csv.tail(3))
print(df_csv.info())
#Q3
df_orders = pd.read_csv("df_orders.csv")
print(df_orders[['Customer_Segment', 'Order_Value']])
print(df_orders.loc[
    df_orders['Order_ID'].between(1005, 1010),
    ['Order_Value', 'Discount_Applied']
])
print(df_orders.iloc[:10, :3])
filtered_orders = df_orders[
    (df_orders['Order_Value'] > 500) &
    (df_orders['Discount_Applied'] == True)
]
print(filtered_orders)
#Q4
df_inventory= pd.read_csv("df_inventory.csv")
print(df_inventory.sort_values('Stock_Quantity', ascending=False))
# Product_Category → ascending
# Unit_Price → descending
print(df_inventory.sort_values(
    ['Product_Category', 'Unit_Price'],
    ascending=[True, False]
))
print(df_inventory.describe())
total_stock = df_inventory['Stock_Quantity'].sum()
average_price = df_inventory['Unit_Price'].mean()
print("Total Stock Quantity:", total_stock)
print("Average Unit Price:", average_price)