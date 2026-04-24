import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folders
os.makedirs("visualizations", exist_ok=True)
os.makedirs("report", exist_ok=True)

print("📊 E-COMMERCE SALES ANALYSIS")
print("-" * 35)

# Load data
df = pd.read_csv("sales_data.csv")

# Show first rows
print("\nFirst 5 Rows:")
print(df.head())

# Basic Metrics
total_revenue = df["Total_Sales"].sum()
highest_sale = df["Total_Sales"].max()
lowest_sale = df["Total_Sales"].min()

print("\nSales Metrics:")
print("Total Revenue:", total_revenue)
print("Highest Sale:", highest_sale)
print("Lowest Sale:", lowest_sale)

# Sales by Product
product_sales = df.groupby("Product")["Total_Sales"].sum()

# Bar Chart
plt.figure(figsize=(8,5))
product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")

# Pie Chart
plt.figure(figsize=(7,7))
product_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/pie_chart.png")

# Report file
with open("report/analysis_report.txt", "w") as f:
    f.write("E-COMMERCE SALES ANALYSIS REPORT\n")
    f.write("------------------------------\n")
    f.write(f"Total Revenue: {total_revenue}\n")
    f.write(f"Highest Sale: {highest_sale}\n")
    f.write(f"Lowest Sale: {lowest_sale}\n\n")
    f.write("Sales by Product:\n")
    f.write(str(product_sales))

print("\n✅ Charts saved in visualizations folder")
print("✅ Report saved in report folder")
print("✅ Project Completed Successfully")