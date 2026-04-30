# Module 9 Assignment: Introduction to Data Analysis with Pandas
# GlobalTech Sales Analysis

# Import required libraries
import pandas as pd
import numpy as np
from io import StringIO

# Welcome message
print("=" * 60)
print("GLOBALTECH QUARTERLY SALES ANALYSIS")
print("=" * 60)

# ----- Simulated CSV content -----
csv_content = """Date,Region,Store,Category,Product,Units,Unit_Price,Total_Sales,Promotion
2024-01-15,North America,NA001,Smartphones,PhoneX,12,899.99,10799.88,No
2024-01-18,Europe,EU002,Computers,LaptopPro,8,1299.99,10399.92,Yes
2024-01-20,Asia,AS001,Audio,WirelessEarbuds,25,149.99,3749.75,No
2024-01-22,North America,NA002,Wearables,SmartWatch,15,249.99,3749.85,No
2024-01-25,Latin America,LA001,Smartphones,PhoneX,7,899.99,6299.93,Yes
2024-01-27,Europe,EU001,Accessories,PhoneCase,35,24.99,874.65,No
2024-01-30,Asia,AS002,Smartphones,PhoneSE,18,499.99,8999.82,No
2024-02-02,North America,NA001,Computers,LaptopPro,6,1299.99,7799.94,No
2024-02-05,Europe,EU002,Wearables,SmartWatch,20,249.99,4999.80,Yes
2024-02-08,North America,NA003,Audio,WirelessEarbuds,30,149.99,4499.70,Yes
2024-02-10,Asia,AS001,Accessories,ChargingCable,45,19.99,899.55,No
2024-02-12,Latin America,LA001,Computers,TabletBasic,12,399.99,4799.88,No
2024-02-15,North America,NA002,Smartphones,PhoneSE,14,499.99,6999.86,No
2024-02-18,Europe,EU001,Audio,BlueSpeaker,22,79.99,1759.78,Yes
2024-02-20,Asia,AS002,Wearables,FitnessTracker,28,129.99,3639.72,No
2024-02-22,North America,NA001,Accessories,PhoneCase,50,24.99,1249.50,Yes
2024-02-25,Latin America,LA002,Smartphones,PhoneX,9,,8099.91,No
2024-02-28,Europe,EU002,Computers,LaptopBasic,10,899.99,8999.90,No
2024-03-02,North America,NA003,Wearables,FitnessTracker,,129.99,2599.80,Yes
2024-03-05,Asia,AS001,Smartphones,PhoneSE,15,499.99,7499.85,No
2024-03-08,Europe,EU001,Accessories,ChargingCable,60,19.99,1199.40,Yes
2024-03-10,North America,NA002,Computers,TabletPro,7,599.99,4199.93,No
2024-03-12,Latin America,LA001,Audio,WirelessEarbuds,18,149.99,2699.82,No
2024-03-15,North America,NA001,Wearables,SmartWatch,12,249.99,2999.88,No
2024-03-18,Europe,EU002,Smartphones,PhoneX,11,899.99,9899.89,Yes
2024-03-20,Asia,AS002,Computers,LaptopPro,6,1299.99,7799.94,No
2024-03-22,North America,NA001,Audio,BlueSpeaker,25,79.99,1999.75,No
2024-03-25,Latin America,LA002,Accessories,PhoneCase,40,,999.60,No
"""

# Load CSV into DataFrame
sales_data_csv = StringIO(csv_content)
sales_df = pd.read_csv(sales_data_csv)

# ----------------------------
# 1. Explore the dataset
# ----------------------------
print("\nFirst 5 rows of sales_df:")
print(sales_df.head())

print("\nDataFrame info:")
print(sales_df.info())

print("\nDataFrame shape:", sales_df.shape)

print("\nSummary statistics for numerical columns:")
print(sales_df.describe())

# ----------------------------
# 2. Column Selection & Analysis
# ----------------------------
print("\nSelected columns (Product, Units, Total_Sales):")
print(sales_df[['Product','Units','Total_Sales']])

total_units = sales_df['Units'].sum(skipna=True)
total_revenue = sales_df['Total_Sales'].sum()
avg_unit_price = sales_df['Unit_Price'].mean(skipna=True)

# ----------------------------
# 3. Row Selection & Filtering
# ----------------------------
na_sales = sales_df[sales_df['Region'] == 'North America']
high_volume_sales = sales_df[sales_df['Units'] > 20]
phonex_promo = sales_df[(sales_df['Product'] == 'PhoneX') & (sales_df['Promotion'] == 'Yes')]
feb_sales = sales_df[sales_df['Date'].str.startswith('2024-02')]

# ----------------------------
# 4. Advanced Analysis
# ----------------------------
best_product = sales_df.groupby('Product')['Total_Sales'].sum().idxmax()
sales_by_region = sales_df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
avg_units_by_category = sales_df.groupby('Category')['Units'].mean()

promo_avg_sales = sales_df[sales_df['Promotion']=='Yes']['Total_Sales'].mean()
no_promo_avg_sales = sales_df[sales_df['Promotion']=='No']['Total_Sales'].mean()
promo_total_revenue = sales_df[sales_df['Promotion']=='Yes']['Total_Sales'].sum()
no_promo_total_revenue = sales_df[sales_df['Promotion']=='No']['Total_Sales'].sum()
promo_comparison = {
    'promo_avg_sales': promo_avg_sales,
    'no_promo_avg_sales': no_promo_avg_sales,
    'promo_total_revenue': promo_total_revenue,
    'no_promo_total_revenue': no_promo_total_revenue
}

# ----------------------------
# 5. Missing Value Detection
# ----------------------------
missing_counts = sales_df.isna().sum()
missing_percentages = (sales_df.isna().sum()/len(sales_df))*100

# ----------------------------
# 6. Insights & Business Analysis
# ----------------------------
top_categories_by_region = sales_df.groupby('Region').apply(lambda x: x.groupby('Category')['Total_Sales'].sum().idxmax())
avg_price_by_category = sales_df.groupby('Category')['Unit_Price'].mean()
product_revenue_analysis = sales_df.groupby('Product')['Total_Sales'].sum()

# Rename column to match required name
product_revenue_analysis = product_revenue_analysis.to_frame(name='total_revenue')

# Add percentage column
product_revenue_analysis['percentage'] = product_revenue_analysis['total_revenue'] / total_revenue * 100

# ----------------------------
# 7. Analysis Report
# ----------------------------
print("\n" + "="*60)
print("GLOBALTECH Q1 2024 SALES ANALYSIS REPORT")
print("="*60)

print("\nOverall Performance:")
print(f"- Total Revenue: ${total_revenue:,.2f}")
print(f"- Total Units Sold: {total_units}")
avg_sale_value = total_revenue / total_units
print(f"- Average Sale Value: ${avg_sale_value:,.2f}")

print("\nRegional Performance:")
for region, revenue in sales_by_region.items():
    print(f"{region}: ${revenue:,.2f}")

print("\nCategory Performance:")
for category in sales_df['Category'].unique():
    avg_units = avg_units_by_category[category]
    avg_price = avg_price_by_category[category]
    print(f"{category}: Avg Units: {avg_units:.1f}, Avg Price: ${avg_price:,.2f}")

print("\nPromotion Effectiveness:")
print(f"- Promoted Items Avg Sale: ${promo_avg_sales:,.2f}")
print(f"- Non-Promoted Items Avg Sale: ${no_promo_avg_sales:,.2f}")
print(f"- Revenue from Promotions: ${promo_total_revenue:,.2f}")

print("\nData Quality Report:")
missing_cols = missing_counts[missing_counts>0].index.tolist()
total_missing = missing_counts.sum()
print(f"- Missing Values Found: {missing_cols}")
print(f"- Total Missing Entries: {total_missing}")

print("\nKEY BUSINESS RECOMMENDATIONS:")
print("1. Focus promotions on top-selling products like PhoneX and LaptopPro to increase revenue.")
print("2. Adjust inventory based on regional top categories to avoid stockouts and overstock.")
print("3. Address missing pricing data in the system to improve accuracy in reporting and analysis.")