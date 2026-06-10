import numpy as np
import pandas as pd
import datetime

# READING FILE
sales_df = pd.read_csv('Online Sales Data.csv')

# CONVERTING STRING DATES TO DATETIME OBJECTS 
dates = sales_df['Date']
new_dates = pd.to_datetime(dates, format="%d/%m/%Y")
sales_df['Date'] = new_dates

# TOP 5 BEST-SELLING PRODUCTS BY TOTAL REVENUE
groupedby_revenue = sales_df.groupby('Product Name')['Total Revenue'].sum()
top_five = groupedby_revenue.sort_values(ascending=False)
print('Here are the top five best selling products by total revenues along with their prices:')
print()                         # FOR BETTER READABILITY
print(top_five.head(5))
print()

# MONTH WITH THE HIGHEST SALES
months = sales_df['Date'].dt.month
groupedby_month = sales_df.groupby(months)['Units Sold'].sum()
month_num = groupedby_month.idxmax()
month_name = datetime.date(1900, month_num, 1).strftime('%B')
print(f'Month {month_name} has the highest sales.')
print()

# AVERAGE VALUE PER TRANSACTION
avg_order_value = sales_df['Total Revenue'].mean()
print(f'Average order value per transaction: ${avg_order_value:.2f}')
print()

# THERE ARE NO MISSING AND DUPLICATED VALUES
print('Missing values per column:')
print(sales_df.isnull().sum())
print()
print(f'Duplicate rows: {sales_df.duplicated().sum()}')
print()

# SUMMARY TABLE WITH TOTAL REVENUE FOR EACH PRODUCT
groupedby_category = sales_df.groupby('Product Category').agg(
    Total_Revenue=('Total Revenue', 'sum'),
    Avg_Order_Value=('Total Revenue', 'mean')
).round(2)

print("Here is the summary table of products' total revenue grouped by category")
print()
print(groupedby_category)

groupedby_category.to_csv('Online Sales Data Results.csv', index=True)

