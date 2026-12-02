# Self-Assessment

# 1. I think someone who has never seen the data before could
# understand my charts because each one has a clear title and
# labels. The charts make it easy to compare the results and
# see which values are higher or lower.

# 2. The South region had the highest revenue at $605,454.95,
# which was about 28.62% higher than the average regional revenue.
#
# December had the highest monthly revenue at $199,684.11,
# which was 26.48% higher than the monthly average.
#
# The average order size was $409.32, while the median was
# $144.99. The median gives a better idea of a typical order
# because larger orders bring the average up.

# 3. The hardest part for me was figuring out how to group
# the data and choose the right chart for each question.
# Once I understood how to do it, the rest became easier.
# I feel more prepared to work on the capstone now.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# ------------------------------------------
# --- Exercise 1 ---
# Which region brings in the most revenue?
# ------------------------------------------
# Add up the revenue for each region and sort from highest to lowest.
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

# Create a bar chart to compare revenue between regions.
plt.figure(figsize=(8, 5))
# --- Exercise 5 ---
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()  

# The South region had the highest revenue with a total of $605,454.95. 

# Seaborn makes it easier to create the chart because I can
# use the column names directly from the DataFrame.

# ------------------------------------
# --- Exercise 2 ---
# Which month had the highest revenue?
# ------------------------------------

# Get the month from each order date.
df["month"] = df["order_date"].dt.month

# Add up the revenue for each month.
monthly_revenue = df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)

# Find the highest month and compare it to the average.
peak_month = monthly_revenue.idxmax()
average_revenue = monthly_revenue.mean()
percent_above = ((monthly_revenue.max() - average_revenue) / average_revenue) * 100

print(monthly_revenue)
print("Peak month:", peak_month)
print("Percentage above average:", round(percent_above, 2))

# Create a line chart to see how revenue changes throughout the year.
plt.figure(figsize=(8, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show() 

# December had the highest revenue at $199,684.11.
# This was 26.48% higher than the average monthly revenue.

# ----------------------------------
# --- Exercise 3 ---
# How are order amounts spread out?
# ----------------------------------

# Find the average and median order size.
print("Mean order size:", round(df["revenue"].mean(), 2))
print("Median order size:", round(df["revenue"].median(), 2))

# Create a histogram to see how order amounts are spread out.
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="purple", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()  

# The average order size was $409.32, and the median was $144.99.
# The distribution appears to be skewed to the right because
# larger orders bring the average up.

# --------------------------------------------------
# --- Exercise 4 ---
# Which product category brings in the most revenue?
# --------------------------------------------------
# Add up the revenue for each product category.
category_revenue = df.groupby("product_category")["revenue"].sum().sort_values(ascending=False)

print(category_revenue)

# I chose a bar chart because it makes it easy to compare revenue
# between product categories.

plt.figure(figsize=(8, 5))
plt.bar(category_revenue.index, category_revenue.values, color="orange")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show() 

# Electronics brought in the most revenue with $622,376.87.
# The business could focus more on electronics since they
# bring in more money than the other product categories. 

# Exercise 6

# Find the total revenue and number of orders for each region.
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

# Find the average order value for each region.
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
).round(2)

print(region_summary)

# Find which region has the most orders.
print("Most orders:", region_summary.loc[region_summary["order_count"].idxmax(), "region"])

# Find which region has the highest average order value.
print("Highest average order value:", region_summary.loc[region_summary["average_order_value"].idxmax(), "region"])

# The South region had the most orders with a total of 1465.
# The North region had the highest average order value at $454.
# Even though the South had more orders, customers in the
# North spent more money per order on average. 

