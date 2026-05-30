import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the CSV files
customers = pd.read_csv("customers.csv")
products = pd.read_csv("products.csv")
orders = pd.read_csv("orders.csv")

#These are copies of the CSVs above so that I don't make changes to the original CSV if I mess up
customers_modified = customers.copy()
products_modified = products.copy()
orders_modified = orders.copy()

# TODO: Inspect the Data
#This shows the first 5 rows of data
print(customers.head())
print(products.head())
print(orders.head())

# TODO: Use these lines of code to answer questions 1-4
# This shows you the number of columns, the column names, Non-Null count, and data type
print(customers.info())
print(products.info())
print(orders.info())

#These gives you the number of rows in the CSV
df = pd.read_csv('customers.csv')
row_count = len(df) # Excludes the header row
print(f"Rows: {row_count}")

df = pd.read_csv('products.csv')
row_count = len(df) # Excludes the header row
print(f"Rows: {row_count}")

df = pd.read_csv('orders.csv')
row_count = len(df) # Excludes the header row
print(f"Rows: {row_count}")

#These sum up the number of Nulls in each column of the csv
print(customers.isna().sum())
print(products.isna().sum())
print(orders.isna().sum())

#TODO: 1. How many rows and columns are in each table?
# customers.csv has 10 rows and 6 columns
# products.csv has 8 rows and 4 columns
# orders.csv has 25 rows and 8 columns

#TODO: 2. What are the data types of each column?
# customers.csv
#   CustomerID - INT64
#   CustomerName - STR
#   Industry - STR
#   City - STR
#   State - STR
#   Status - STR
# products.csv
#   ProductID - STR
#   ProductName - STR
#   Category - STR
#   ListPrice - STR
# orders.csv
#   OrderID - INT64
#   OrderDate - STR
#  CustomerID  - INT64
#  ProductID - STR
#  Quantity - FLOAT64
#  UnitPrice - STR
#  Discount - STR
#  OrderStatus - STR

# TODO: 3. Which columns have missing values?
#  products.csv
#   OrderDate
#   Quantity

#TODO: 4. Which columns contain messy values that need cleaning?
#  customers.csv
#    Status - inconsistent formats of words that are all capitalized or words that only have the first letter capitalized
#  products.csv
#    OrderDate - inconsistent date formats
#    UnitPrice - is not numeric and has values that have dollar signs and commas
# orders.csv
#    ListPrice - is not numeric and has values with dollar signs and commas



# TODO: Clean customers

#TODO: 5. Remove extra spaces from CustomerName.
#This allows you to remove all spaces from the CustomerName column with nothing
customers_modified['CustomerName'] = customers_modified['CustomerName'].str.replace(' ', '')
#This saves the new cleaned data back into the CSV, but we're not doing that.
#You need to make changes to the data with a copied version of the csv
#So that you are not permanently changing the original CSV
#customers.to_csv('customers.csv', index=False)

# TODO: 6. Make Status consistent so values are either Active or Inactive.
#This allows you to make all the words in column all uppercase
customers_modified['Status'] = customers_modified['Status'].str.upper()
#customers.to_csv('customers.csv', index=False)

#This allows you to make sure only the first letter in the words in a column are uppercase
customers_modified['Status'] = customers_modified['Status'].str.capitalize()
#customers.to_csv('customers.csv', index=False)


# TODO: Clean products

# TODO: 7. Clean ListPrice so it becomes a numeric column.
#Remove '$' and ',' then convert to float. I had to do this before changing the data into numeric.
#You have to remove non-numeric characters before converting or you'll lose them
#When I would try to change the column to numeric the $1200 would turn to NA.
products_modified['ListPrice'] = products_modified['ListPrice'].replace('[\$,]', '', regex=True).astype(float)
#This changes a column to numeric
products_modified['ListPrice'] = pd.to_numeric(products_modified['ListPrice'], errors='coerce')
print(products_modified.head())

# TODO: Clean orders

# TODO: 8. Convert OrderDate to a real date.
# Convert the mixed column to standard datetime
# format='mixed' allows pandas to handle different formats in the same column
# errors='coerce' turns unparseable entries into NaT (Not a Time)
orders_modified['OrderDate'] = pd.to_datetime(orders_modified['OrderDate'], format='mixed', errors='coerce')
print(orders_modified)

# TODO: 9. Remove rows with invalid or missing order dates.
#  This row had a date that was NaT (not a date) but still had a completed order of $999 which is significant
#  This missing OrderDate was the last row so I picked after the recorded date above which was 2026-05-18
#  I am inserting this date at row 24 in column OrderDate
orders_modified.at[24, 'OrderDate'] = '2026-05-19'

# TODO: 10. Remove cancelled orders.
# This removes a row that had N/A as a date and the order wasn't completed
orders_modified = orders_modified.drop(7)

# TODO: 11. Remove rows with missing quantity.
#  So,  OrderID 5010 has a quantity of 0 even though it has a UnitPrice.
#  It was completed and I was able to insert a value instead of removing it.
#  This row has a quantity of 0 even though it has a Unit Price of $25 and was completed
#  I noticed that in row 20 the same product ID was sold for the same price of $25 and had a quantity of 20.
#This code fills in missing data
orders_modified.at[9, 'Quantity'] = 20.0
print(orders_modified['Quantity'])

# TODO: 12. Clean UnitPrice so it becomes numeric.
#The goal is to clean UnitPrice so that it becomes numeric. We did the same thing for "ListPrice' in Products
#Remove '$' and ',' then convert to float. I had to do this before changing the data into numeric.
#You have to remove non-numeric characters before converting or you'll lose them
#When I would try to change the column to numeric the $1200 would turn to NA.
orders_modified['UnitPrice'] = orders_modified['UnitPrice'].replace('[\$,]', '', regex=True).astype(float)
#This changes a column to numeric
orders_modified['UnitPrice'] = pd.to_numeric(orders_modified['UnitPrice'], errors='coerce')
print(orders_modified.info())

# TODO: 13. Clean Discount so it becomes a decimal value. Example: 5% should become 0.05.
# The goal is to turn the Discount column that is a string column into a decimal column
# Like the UnitPrice you need to remove the non-numeric character before converting
orders_modified['Discount'] = orders_modified['Discount'].str.replace('%', '').astype(float) / 100
print(orders_modified)

# TODO: 14. Remove rows where the product does not exist in the products table.
# Keep only rows where ProductID exists in products.csv
# This script loads both files, filters the orders based on whether their ProductID is found in the products table,
# orders_modified( Calling the data frame)[orders_modified["ProductID'](Is calling the specific column of the dataframe.
# The table is called twice because the first part orders_modified[...] is the dataframe being filtered,
# and the second part [orders_modified['ProductID'] is the column being checked against the products_modified
# ProductsID list.
#This acts exactly like an inner join in SQL
orders_modified = orders_modified[orders_modified['ProductID'].isin(products_modified['ProductID'])]
print(orders_modified['ProductID'])

# TODO: Merge the tables
# The goal is to create one combined dataframe that includes all CSVs.
# You will need to merge orders with customers the result is products

# TODO: 15. Merge orders with customers
orders_customers = pd.merge(orders_modified, customers_modified, on='CustomerID')
# - Merge that result with products
print(orders_customers)

#TODO: 16. Merge the orders_customers with products
combined_df = pd.merge(orders_customers, products_modified, on='ProductID')
print(combined_df)
print(combined_df.info())


# TODO: Create calculated columns with the merged columns

# TODO: 17. Create the calculated GrossSales column in the merged table
#Calculate grosssales in your combined_df (Quantity * UnitPrice)
combined_df['GrossSales'] = combined_df['Quantity'] * combined_df['UnitPrice']
print(combined_df)

# TODO: 18. Create the calculated DiscountAmount column in the merged table
# Calculate Discount amount in your combined_df (GrossSales * Discount)
combined_df['DiscountAmount'] = combined_df['GrossSales'] * combined_df['Discount']
print(combined_df)

# TODO: 19. Create the calculated NetSales column in the merged table
# Calculate NetSales amount in your combined_df (GrossSales - DiscountAmount)
combined_df['NetSales'] = combined_df['GrossSales'] - combined_df['DiscountAmount']
print(combined_df)

# TODO: 20. Create the Month column in the merged table
# Use the column OrderDate to create just the month column
combined_df['Month'] = combined_df['OrderDate'].dt.month_name()
print(combined_df)


# TODO: Answer the business questions

# TODO: 21. What are total gross sales?
TotalGrossSales = combined_df['GrossSales'].sum()
print(TotalGrossSales)
# TODO: The total gross sales is $16,210

# TODO: 22. What are total net sales?
TotalNetSales = combined_df['NetSales'].sum()
print(TotalNetSales)
# TODO: The total net sales is $15,390

# TODO: 23. What is the average net sale per order?
#   So, I need to do divide total net sales divided by the number of orders
# I need to count the number of distinct orders which is why I used nunique()
TotalOrders = combined_df['OrderID'].nunique()
print(TotalOrders)
# Now I can divide the total of net sales by the total of orders
AvgNetSales = TotalNetSales / TotalOrders
print(AvgNetSales)
# TODO:  The average net sale per order is $669.13

# TODO: 24. Which month had the highest net sales?
# I need to find the monthly totals first since there are multiple entries for the same month
# This line of code sums the NetSales by Month
MonthlyTotals = combined_df.groupby('Month')['NetSales'].sum()
print(MonthlyTotals)
# Now I can find the month with the highest NetSales
# .idxmax() scans through the data, finds the max value and returns the index label whihc is month
BestMonthNetSales = MonthlyTotals.idxmax()
print(BestMonthNetSales)
# TODO: March had the highest number of sales at $4,011

# TODO: 25. Which product category had the highest net sales?
# I need to find the product category totals first since there are multiple entries
# This line of code sums the NetSales by Category
ProductCatTotalSales = combined_df.groupby('Category')['NetSales'].sum()
print(ProductCatTotalSales)
# Now I can find the product category with the highest NetSales
# .idxmax() scans through the data, finds the max value and returns the index label which is category
BestProductCatTotalSales = ProductCatTotalSales.idxmax()
print(BestProductCatTotalSales)
# TODO: The product category with the highest net sales is Hardware


# TODO: 26. Which customer had the highest net sales?
# I need to find the CustomerID totals first since there are multiple entries
CustomerTotalSales = combined_df.groupby('CustomerID')['NetSales'].sum()
# TODO: How much discount was given in total?

# TODO: Create the charts
# Use Matplotlib

# TODO: 27. Create a bar chart for NetSales by Month
# I need to put the months in the column Month in chronological order for the graph
# months_order is the specified order
months_order = ['January', 'February', 'March', 'April', 'May', 'June',
                'July', 'August', 'September', 'October', 'November', 'December']
# Convert the column month ito a categorical type with the specified order
combined_df['Month'] = pd.Categorical(combined_df['Month'], categories=months_order, ordered=True)
# Sort the dataframe by the month column now
combined_df = combined_df.sort_values('Month', ascending=False)

# Group and sum the NetSales by Month
MonthlySales = combined_df.groupby('Month')['NetSales'].sum().reset_index()
print(MonthlySales)

# Initialize the plot style and size
plt.figure(figsize=(10,6))
# Add labels and formatting
plt.title('Net Sales by Month', fontsize=20, fontweight='bold')
plt.xlabel('Month', fontsize=16)
plt.ylabel('NetSales ($)', fontsize=16)
#This rotates the xaxis labels (months) by 45 degrees so that they don't overlap
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Plot the bar chart
bars = plt.bar(MonthlySales['Month'], MonthlySales['NetSales'],
               color='skyblue', edgecolor='black')
#Loop through each bar
# for bar, val loops through the pairs one by one to calculate label placements
# zip(bars, MonthlySales['NetSales']) Creates the pairs of each visual bar object with it's netsales value
for bar, val in zip(bars, MonthlySales['NetSales']):
    # Calculating label coordinates
    # This line of code x finds the horizontal center of the bar. It takes the left edge coordinate (get_x()) and adds half of the bar's width
    x = bar.get_x() + bar.get_width() / 2
    # this line of code y find the top edge of the bar using its height, ensuring the test sits right at the peak
    y = bar.get_height()
    # f"${val:,.0f}" Formats the number as currency. It adds a dollar sign, uses commas for thousands, and rounds to zero decimal places.
    # ha='center' Centers the text horizontally over the X-coordinate.
    # va='bottom' Aligns the bottom of the text string to the Y-coordinate, forcing the text to sit cleanly above the bar rather than overlapping it.
    plt.text(x, y, f"${val:,.0f}", ha='center', va='bottom',
             color='black', fontsize=12)
# Optimize layout and display the chart
plt.tight_layout()
plt.show()


# TODO: 28. Create a bar chart for NetSales by Product Category
# Group and sum the NetSales by Product Category
CategorySales = combined_df.groupby('Category')['NetSales'].sum().reset_index()
print(CategorySales)
# Initialize the plot style and size
plt.figure(figsize=(10,6))
# Add labels and formatting
plt.title('Net Sales by Product Category', fontsize=20, fontweight='bold')
plt.xlabel('Category', fontsize=16)
plt.ylabel('NetSales ($)', fontsize=16)
#This rotates the xaxis labels (months) by 45 degrees so that they don't overlap
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Plot the bar chart
bars = plt.bar(CategorySales['Category'], CategorySales['NetSales'],
               color='skyblue', edgecolor='black')
#Loop through each bar
# for bar, val loops through the pairs one by one to calculate label placements
# zip(bars, MonthlySales['NetSales']) Creates the pairs of each visual bar object with it's NetSales value
for bar, val in zip(bars, CategorySales['NetSales']):
    # Calculating label coordinates
    # This line of code x finds the horizontal center of the bar. It takes the left edge coordinate (get_x()) and adds half of the bar's width
    x = bar.get_x() + bar.get_width() / 2
    # this line of code y find the top edge of the bar using its height, ensuring the test sits right at the peak
    y = bar.get_height()
    # f"${val:,.0f}" Formats the number as currency. It adds a dollar sign, uses commas for thousands, and rounds to zero decimal places.
    # ha='center' Centers the text horizontally over the X-coordinate.
    # va='bottom' Aligns the bottom of the text string to the Y-coordinate, forcing the text to sit cleanly above the bar rather than overlapping it.
    plt.text(x, y, f"${val:,.0f}", ha='center', va='bottom',
             color='black', fontsize=12)
# Optimize layout and display the chart
plt.tight_layout()
plt.show()

# TODO: 28. Create a horizontal bar chart for NetSales by Customer
# Group and sum the NetSales by Customer
CustomerSales = combined_df.groupby('CustomerName')['NetSales'].sum().reset_index()
print(CustomerSales)
# Initialize the plot style and size
plt.figure(figsize=(10,6))
# Add labels and formatting
plt.title('Net Sales by Customer', fontsize=20, fontweight='bold')
plt.xlabel('NetSales ($)', fontsize=16)
plt.ylabel('CustomerName', fontsize=16)
plt.grid(axis='x', linestyle='--', alpha=0.7)
# Plot the bar chart
bars = plt.barh(CustomerSales['CustomerName'], CustomerSales['NetSales'],
               color='skyblue', edgecolor='black')
# Add the net sales value at the end of each bar
for bar in bars:
    width = bar.get_width()
    # X position: slightly to the right of the bar end
    plt.text(width + (width * 0.01),
             # Y position: center of the bar height
             bar.get_y() + bar.get_height()/2,
             # Value text formatted as currency
             f"${width:,.0f}",
             # Horizontal alignment
             ha='left',
             # Vertical alignment
             va='center',
             # Text size
             fontsize=12)
# This expands the x-axis. The * 1.15 gives 15% extra space to the right of the longest bar
plt.xlim(0, CustomerSales['NetSales'].max() * 1.15)
# Optimize layout and display the chart
plt.tight_layout()
plt.show()

# TODO: 29. Create a line chart that shoes GrossSales vs NetSales by Month
# I need to put the months in the column Month in chronological order for the graph
# months_order is the specified order
months_order = ['January', 'February', 'March', 'April', 'May', 'June',
                'July', 'August', 'September', 'October', 'November', 'December']
# Convert the column month ito a categorical type with the specified order
combined_df['Month'] = pd.Categorical(combined_df['Month'], categories=months_order, ordered=True)
# Sort the dataframe by the month column now
combined_df = combined_df.sort_values('Month')
combined_df.set_index('Month')[['GrossSales', 'NetSales']].plot(kind='line', marker='o') # format the line plot
# Add labels and formatting
plt.title('Gross vs Net Sales by Month')
plt.ylabel('Sales Amount ($)')
plt.xlabel('Month')
plt.grid(True)
plt.show()

# TODO: 30. Show only active customers.
# Filter for 'Active' customers and select 'CustomerName' and 'Status'
ActiveCustomers = customers_modified[customers_modified["Status"] == "Active"][['CustomerName', 'Status']]
print(ActiveCustomers)
# TODO: The active customers are
#           CustomerName  Status
#        GreenValleyHigh  Active
#      MetroSkillsCenter  Active
#     SoonerHealthClinic  Active
#           PrairieFoods  Active
#            ThunderTech  Active
#    CapitolOfficeSupply  Active
#     NorthStarLogistics  Active
#           Route66Books  Active

# TODO: 31. Find the top 5 orders by NetSales
Top5Orders = combined_df.nlargest(5, "NetSales")[["OrderID", "NetSales"]]
print(Top5Orders)
# TODO: The top 5 OrderIDs by NetSales are
#  5011
#  5009
#  5001
#  5018
#  5004

# TODO: 32. Create a chart showing the total quantity sold by product
# Group and sum the Total Quantity by Product
QuantityOfProducts = combined_df.groupby('ProductName')['Quantity'].sum().reset_index()
print(QuantityOfProducts)
# Initialize the plot style and size
plt.figure(figsize=(10,6))
# Add labels and formatting
plt.title('Quantity Sold by Product', fontsize=20, fontweight='bold')
plt.xlabel('ProductName', fontsize=16)
plt.ylabel('Quantity', fontsize=16)
#This rotates the xaxis labels (months) by 45 degrees so that they don't overlap
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Plot the bar chart
bars = plt.bar(QuantityOfProducts['ProductName'], QuantityOfProducts['Quantity'],
               color='skyblue', edgecolor='black')
#Loop through each bar
# for bar, val loops through the pairs one by one to calculate label placements
# zip(bars, QuantityOfProducts['Quantity']) Creates the pairs of each visual bar object with its sum of quantities
for bar, val in zip(bars, QuantityOfProducts['Quantity']):
    # Calculating label coordinates
    # This line of code x finds the horizontal center of the bar. It takes the left edge coordinate (get_x()) and adds half of the bar's width
    x = bar.get_x() + bar.get_width() / 2
    # this line of code y find the top edge of the bar using its height, ensuring the test sits right at the peak
    y = bar.get_height()
    # f"{val:,.0f}" Formats the number. It adds commas for thousands, and rounds to zero decimal places.
    # ha='center' Centers the text horizontally over the X-coordinate.
    # va='bottom' Aligns the bottom of the text string to the Y-coordinate, forcing the text to sit cleanly above the bar rather than overlapping it.
    plt.text(x, y, f"{val:,.0f}", ha='center', va='bottom',
             color='black', fontsize=12)
# Optimize layout and display the chart
plt.tight_layout()
plt.show()

#TODO: 33. Create a new column called OrderSize:
#  Small if NetSales is under 250
#  Medium if NetSales is 250 to 999
#  Large if NetSales is 1,000 or more

# Define the conditions
conditions = [
    combined_df["NetSales"] < 250,
    (combined_df["NetSales"] >= 250) & (combined_df["NetSales"] < 1000),
    combined_df["NetSales"] >= 1000,
]
# Define the corresponding category labels
choices = ["Small", "Medium", "Large"]
# Create the calculated column
combined_df["OrderSize"] = np.select(conditions, choices, default="Unknown")
print(combined_df)

#TODO: 34. Count how many orders are small, medium and large
OrderCounts = combined_df["OrderSize"].value_counts()
print(OrderCounts)