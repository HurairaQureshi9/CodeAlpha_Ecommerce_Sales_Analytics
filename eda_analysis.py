"""
CodeAlpha Project 1: E-Commerce Sales Data Analysis
Run from project root: python src/eda_analysis.py
Outputs summary CSVs and charts under reports/ and visuals/.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "Ecommerce_Cleaned_Data.csv"
REPORTS = ROOT / "reports"
VISUALS = ROOT / "visuals"
REPORTS.mkdir(exist_ok=True)
VISUALS.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")

required = ["InvoiceNo", "Quantity", "UnitPrice", "Revenue", "Country", "InvoiceDate"]
missing_cols = [c for c in required if c not in df.columns]
if missing_cols:
    raise ValueError(f"Required columns missing: {missing_cols}")

# Quality and KPI summary
quality = pd.DataFrame({
    "metric": ["rows", "columns", "duplicate_rows", "missing_cells", "invalid_dates",
               "negative_or_zero_quantity", "negative_unit_price"],
    "value": [len(df), len(df.columns), int(df.duplicated().sum()),
              int(df.isna().sum().sum()), int(df["InvoiceDate"].isna().sum()),
              int((df["Quantity"] <= 0).sum()), int((df["UnitPrice"] < 0).sum())]
})
quality.to_csv(REPORTS / "data_quality_report.csv", index=False)

kpis = pd.DataFrame([{
    "total_revenue": df["Revenue"].sum(),
    "unique_orders": df["InvoiceNo"].nunique(),
    "unique_customers": df["CustomerID"].nunique(),
    "quantity_sold": df["Quantity"].sum(),
    "average_order_value": df["Revenue"].sum() / df["InvoiceNo"].nunique(),
    "countries": df["Country"].nunique(),
    "products": df["Description"].nunique()
}])
kpis.to_csv(REPORTS / "kpi_summary.csv", index=False)

df["MonthStart"] = df["InvoiceDate"].dt.to_period("M").dt.to_timestamp()
monthly = df.groupby("MonthStart", dropna=True)["Revenue"].sum().reset_index()
monthly.to_csv(REPORTS / "monthly_revenue.csv", index=False)
country = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False).head(10).reset_index()
country.to_csv(REPORTS / "top_10_countries.csv", index=False)
product = df.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10).reset_index()
product.to_csv(REPORTS / "top_10_products.csv", index=False)

# Charts
plt.figure(figsize=(11, 5))
plt.plot(monthly["MonthStart"], monthly["Revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue"); plt.xticks(rotation=45); plt.tight_layout()
plt.savefig(VISUALS / "monthly_revenue.png", dpi=160); plt.close()

plt.figure(figsize=(10, 6))
plot_country = country.sort_values("Revenue")
plt.barh(plot_country["Country"], plot_country["Revenue"])
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue"); plt.tight_layout()
plt.savefig(VISUALS / "top_10_countries.png", dpi=160); plt.close()

plt.figure(figsize=(10, 6))
plot_product = product.sort_values("Revenue")
plt.barh(plot_product["Description"].str.slice(0, 45), plot_product["Revenue"])
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue"); plt.tight_layout()
plt.savefig(VISUALS / "top_10_products.png", dpi=160); plt.close()

print("EDA completed successfully.")
print(kpis.to_string(index=False))
print(f"Reports saved to: {REPORTS}")
print(f"Charts saved to: {VISUALS}")
