import pandas as pd
import matplotlib.pyplot as plt

# Load HUL financial data
data = pd.read_csv("data/financial_data.csv")

# Display financial data
print("\nHUL FINANCIAL ANALYSIS")
print("=" * 45)
print(data.to_string(index=False))

# Calculate revenue growth
revenue = data[data["Metric"] == "Revenue from Operations"]

values = revenue[
    ["FY2022-23", "FY2023-24", "FY2024-25"]
].iloc[0]

growth = values.pct_change() * 100
growth = growth.round(2)

print("\nREVENUE GROWTH")
print("=" * 45)
print(growth)

# Calculate net profit margin
profit = data[data["Metric"] == "Profit After Tax"]

profit_values = profit[
    ["FY2022-23", "FY2023-24", "FY2024-25"]
].iloc[0]

margin = (profit_values / values) * 100
margin = margin.round(2)

print("\nNET PROFIT MARGIN (%)")
print("=" * 45)
print(margin)

# Create revenue chart
plt.figure(figsize=(9, 5))
plt.plot(values.index, values.values, marker="o")
plt.title("HUL Revenue from Operations")
plt.xlabel("Financial Year")
plt.ylabel("Revenue (INR Crore)")
plt.grid(True)
plt.tight_layout()

plt.savefig("visualisations/revenue_trend.png")
plt.close()

print("\nAnalysis completed successfully!")
# Profitability comparison chart

plt.figure(figsize=(9, 5))

plt.plot(
    margin.index,
    margin.values,
    marker="o",
    label="Net Profit Margin"
)

plt.title("HUL Net Profit Margin Trend")
plt.xlabel("Financial Year")
plt.ylabel("Net Profit Margin (%)")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("visualisations/profitability_trend.png")

plt.close()

# NET PROFIT MARGIN CHART

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/financial_data.csv")

years = ["FY2022-23", "FY2023-24", "FY2024-25"]

income = df[df["Metric"] == "Total Income"][years].iloc[0]
profit = df[df["Metric"] == "Profit After Tax"][years].iloc[0]

margin = (profit / income) * 100

plt.figure(figsize=(9, 5))
plt.plot(years, margin, marker="o", linewidth=2)

plt.title("HUL Net Profit Margin (FY2022-23 to FY2024-25)")
plt.xlabel("Financial Year")
plt.ylabel("Net Profit Margin (%)")
plt.grid(True)

plt.tight_layout()
plt.savefig("visualisations/net_profit_margin.png")
plt.close()
# RETURN ON EQUITY (ROE)

equity = df[df["Metric"] == "Total Equity"][years].iloc[0]
# FINANCIAL RATIO ANALYSIS

assets = df[df["Metric"] == "Total Assets"][years].iloc[0]
equity = df[df["Metric"] == "Total Equity"][years].iloc[0]

roa = (profit / assets) * 100
roe = (profit / equity) * 100
asset_turnover = income / assets

print("\nFINANCIAL RATIO ANALYSIS")
print("=" * 45)

print("\nRETURN ON ASSETS (ROA %)")
print(roa.round(2))

print("\nRETURN ON EQUITY (ROE %)")
print(roe.round(2))

print("\nASSET TURNOVER RATIO")
print(asset_turnover.round(2))

# SAVE RATIO RESULTS

ratio_data = pd.DataFrame({
    "ROA (%)": roa,
    "ROE (%)": roe,
    "Asset Turnover": asset_turnover
})

ratio_data.to_csv("reports/financial_ratios.csv", index=False)

# ROA CHART

plt.figure(figsize=(9, 5))
plt.plot(years, roa, marker="o")
plt.title("HUL Return on Assets")
plt.xlabel("Financial Year")
plt.ylabel("ROA (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("visualisations/return_on_assets.png")
plt.close()

# ROE CHART

plt.figure(figsize=(9, 5))
plt.plot(years, roe, marker="o")
plt.title("HUL Return on Equity")
plt.xlabel("Financial Year")
plt.ylabel("ROE (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("visualisations/return_on_equity.png")
plt.close()

# ASSET TURNOVER CHART

plt.figure(figsize=(9, 5))
plt.plot(years, asset_turnover, marker="o")
plt.title("HUL Asset Turnover Ratio")
plt.xlabel("Financial Year")
plt.ylabel("Asset Turnover")
plt.grid(True)
plt.tight_layout()
plt.savefig("visualisations/asset_turnover.png")
plt.close()

print("\nAll financial ratios and charts saved successfully!")

