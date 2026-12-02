import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])


# --- Exercise 1 ---
# Which region brings in the most revenue?

# Add up the revenue for each region and sort from highest to lowest.
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

# Create a bar chart to compare revenue between regions.
plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show() 

# --- Exercise 2 ---
# Which month had the highest revenue?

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