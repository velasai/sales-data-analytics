import pandas as pd
import matplotlib.pyplot as plt

# ---------- LOAD + CLEAN ----------

df = pd.read_csv("data/sales_data.csv", encoding="latin1")
print("Original shape:", df.shape)

df = df.drop_duplicates()

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)

df["Postal Code"] = df["Postal Code"].fillna(0).astype(int)

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

print("Cleaned shape:", df.shape)

df.to_csv("data/cleaned_sales.csv", index=False)
print("Saved: data/cleaned_sales.csv")

# ---------- ANALYSIS ----------

monthly_sales = df.groupby("Month")["Sales"].sum()
print("\nMonthly Sales (first 5):")
print(monthly_sales.head())

top_products = df.groupby("Product Name")["Sales"].sum().nlargest(5)
print("\nTop 5 Products:")
print(top_products)

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nRegion wise Sales:")
print(region_sales)

category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nCategory wise Sales:")
print(category_sales)

year_sales = df.groupby("Year")["Sales"].sum()
print("\nYear wise Sales:")
print(year_sales)

# ---------- CHARTS ----------

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

monthly_sales.plot(ax=axes[0, 0], marker="o", color="teal")
axes[0, 0].set_title("Monthly Sales Trend")
axes[0, 0].tick_params(axis="x", rotation=90, labelsize=7)

top_products.sort_values().plot(kind="barh", ax=axes[0, 1], color="orange")
axes[0, 1].set_title("Top 5 Products")
axes[0, 1].set_ylabel("")

region_sales.plot(kind="bar", ax=axes[1, 0], color="steelblue")
axes[1, 0].set_title("Sales by Region")
axes[1, 0].tick_params(axis="x", rotation=0)

category_sales.plot(kind="pie", ax=axes[1, 1], autopct="%1.1f%%")
axes[1, 1].set_title("Sales by Category")
axes[1, 1].set_ylabel("")

plt.tight_layout()
plt.savefig("dashboard/analysis_charts.png", dpi=150)
print("\nChart saved: dashboard/analysis_charts.png")
plt.show()