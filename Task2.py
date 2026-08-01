import pandas as pd

df1 = pd.read_csv("Unemployment in India.csv")
df2 = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

print("File 1 shape:", df1.shape)
print(df1.columns.tolist())
print(df1.head())

print("\nFile 2 shape:", df2.shape)
print(df2.columns.tolist())
print(df2.head())
df1.columns = df1.columns.str.strip()
df2.columns = df2.columns.str.strip()

print(df1.columns.tolist())
print(df2.columns.tolist())
print("File 1 missing values:")
print(df1.isnull().sum())

print("\nFile 2 missing values:")
print(df2.isnull().sum())
print(df1[df1.isnull().any(axis=1)])
df1 = df1.dropna()
print(df1.shape)
df1["Date"] = pd.to_datetime(df1["Date"], errors="coerce", dayfirst=True)
df2["Date"] = pd.to_datetime(df2["Date"], errors="coerce", dayfirst=True)

print("File 1 unparseable dates:", df1["Date"].isnull().sum())
print("File 2 unparseable dates:", df2["Date"].isnull().sum())

print("File 1 date range:", df1["Date"].min(), "to", df1["Date"].max())
print("File 2 date range:", df2["Date"].min(), "to", df2["Date"].max())
print("File 1 duplicate rows:", df1.duplicated().sum())
print("File 2 duplicate rows:", df2.duplicated().sum())
print("File 1 - Unemployment Rate stats:")
print(df1["Estimated Unemployment Rate (%)"].describe())

print("\nFile 1 - Average unemployment rate by Region:")
print(df1.groupby("Region")["Estimated Unemployment Rate (%)"].mean().sort_values(ascending=False))

print("\nFile 1 - Average unemployment rate by Area (Rural vs Urban):")
print(df1.groupby("Area")["Estimated Unemployment Rate (%)"].mean())
pre_covid = df1[df1["Date"] < "2020-03-01"]
covid_period = df1[df1["Date"] >= "2020-03-01"]

print("Average unemployment BEFORE COVID (pre-March 2020):", pre_covid["Estimated Unemployment Rate (%)"].mean())
print("Average unemployment DURING COVID (March 2020 onward):", covid_period["Estimated Unemployment Rate (%)"].mean())

print("\nMonthly average unemployment rate (File 1):")
monthly = df1.groupby(df1["Date"].dt.to_period("M"))["Estimated Unemployment Rate (%)"].mean()
print(monthly)
df2["Month"] = df2["Date"].dt.month
seasonal = df2.groupby("Month")["Estimated Unemployment Rate (%)"].mean()
print(seasonal)
import matplotlib.pyplot as plt

monthly = df1.groupby(df1["Date"].dt.to_period("M"))["Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(10, 5))
monthly.plot(kind="line", marker="o")
plt.title("Average Unemployment Rate Over Time (India)")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.axvline(x="2020-03", color="red", linestyle="--", label="COVID Lockdown Begins")
plt.legend()
plt.tight_layout()
plt.savefig("unemployment_trend.png")
plt.show()
region_avg = df1.groupby("Region")["Estimated Unemployment Rate (%)"].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
region_avg.plot(kind="bar", color="steelblue")
plt.title("Average Unemployment Rate by Region (India)")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("unemployment_by_region.png")
plt.show()