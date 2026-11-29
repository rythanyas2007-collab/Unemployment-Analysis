import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment in India.csv")


# Display first five rows
print("First Five Rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Convert Date column into datetime
df["Date"] = pd.to_datetime(
    df["Date"],
    dayfirst=True,
    errors="coerce"
)

# Remove rows with missing dates
df = df.dropna(subset=["Date"])

# Sort data according to date
df = df.sort_values("Date")

print("\nCleaned Dataset:")
print(df.head())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Average unemployment rate
print("\nAverage Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].mean())

# Maximum unemployment rate
print("\nMaximum Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].max())

# Minimum unemployment rate
print("\nMinimum Unemployment Rate:")
print(df["Estimated Unemployment Rate (%)"].min())

# State-wise unemployment rate
print("\nState-wise Unemployment Rate:")
print(
    df.groupby("Region")[
        "Estimated Unemployment Rate (%)"
    ].mean().sort_values(ascending=False)
)

state_data = df.groupby("Region")[
    "Estimated Unemployment Rate (%)"
].mean().sort_values(ascending=False)


plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Area",
    y="Estimated Unemployment Rate (%)"
)

plt.title("Rural vs Urban Unemployment")
plt.xlabel("Area")
plt.ylabel("Unemployment Rate (%)")

plt.savefig("rural_urban.png")
plt.show()