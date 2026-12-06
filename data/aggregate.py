import seaborn as sns 
import pandas as pd 
df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"]) # add in parse

print(df.head()) # top 5 rows

print(df.groupby("region")["revenue"].sum().reset_index()) # groupby region and sum

df["month"]= df["order_date"].dt.month # DOES NOT WORK 

print(df["month"])

# "count" counts non-blank values 
by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index() # groupby region and sum revenue and count order_id
by_region["avo"] = by_region["revenue"] / by_region["order_id"] # average order value

print(by_region.sort_values("avo", ascending=False))

# Exercise 1 Revenue by Region 
by_region = (df.groupby("region")["revenue"].sum().reset_index()).sort_values("revenue", ascending=False)


import matplotlib.pyplot as plt
plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="skyblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png",dpi=150)
plt.close()

#Exercise 2 Monthly Revenue Trend
q_2monthly = df.groupby("month")["revenue"].sum().reset_index()
plt.figure(figsize=(10,5))
plt.plot(q_2monthly["month"], q_2monthly["revenue"], marker="o", linewidth=2, color="skyblue")
plt.xticks(range(1, 13)) # set x-ticks to be 1-12 for months
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_monthly_revenue_trend.png", dpi=150)
plt.close()

#Exercise 3: Order Size Distribution
plt.figure(figsize=(10,5))
plt.hist(df["revenue"], bins=20, color="skyblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q1_order_size_distribution.png", dpi=150)
plt.close()

print("Mean order size:", df["revenue"].mean())
print("Median order size:", df["revenue"].median())

#Exercise 4: Average Order Value by Region
q4_avo = (df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index())
q4_avo["avo"] = q4_avo["revenue"] / q4_avo["order_id"]
q4_avo = q4_avo.sort_values("avo", ascending=False)

plt.figure(figsize=(10,5))
plt.bar(q4_avo["region"], q4_avo["avo"], color="teal")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_average_order_value_by_region.png", dpi=150)
plt.close()

#Exercise 5:  Revenue by Region 
q1_region = (df.groupby("region")["revenue"].sum().reset_index()).sort_values("revenue", ascending=False)
plt.figure(figsize=(10,5))
sns.barplot(x="region", y="revenue", data=q1_region, palette="Blues_d")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()

#Exercise 6: Multiiple Aggregations 
region_summary = (df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index())
region_summary["avo"] = region_summary["revenue"] / region_summary["order_id"]
print(region_summary)


# Self Reflection Questions

# Question 1: 
# No, becasue the titles currently only describe the 
# variables rather than the main takeaways.
# Use action oriented titles stating the kay 
# findings directly. Add data labels ontop of the bars, and use the month names. 

# Question 2:
# •Revenue by Region: [Top Region] drove \([X] in revenue, 
# which is [Z]\% above the regional average of\)[Avg].
# Monthly Revenue: Monthly revenue peaked in [Month] at 
# \([X], which is [Z]\% higher than the monthly average of\)[Avg].
# Order Distribution: The mean order size was $[Mean] compared to a median of 
# \([Median], indicating that most orders cluster around\)[Median] while a few large orders pull the average up.

# Question 3:
# The hardest part of the lab was figuring out why my dates weren't working when I tried 
# to pull out the month, which I fixed by manually converting the date column. For the capstone, 
# I just need to remember the exact code for grouping data and make sure I give every saved chart a 
# different file name so I don't accidentally save over my own work.

