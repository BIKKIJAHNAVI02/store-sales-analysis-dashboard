import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv(r"C:\Users\HP\OneDrive\Documents\store_sales.csv")

# Display first 5 rows
print("First 5 Rows:")
print(df.head())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Basic Analysis
print("\nTotal Sales:", df["sales"].sum())
print("Average Sales:", df["sales"].mean())
print("Highest Sale:", df["sales"].max())
print("Lowest Sale:", df["sales"].min())

# Store Analysis
print("\nSales by Store:")
print(df.groupby("store")["sales"].sum())

# Promotion Analysis
print("\nAverage Sales by Promotion:")
print(df.groupby("promo")["sales"].mean())

# Holiday Analysis
print("\nAverage Sales by Holiday:")
print(df.groupby("holiday")["sales"].mean())

# Sales Chart
store_sales = df.groupby("store")["sales"].sum()

store_sales.plot(kind="bar")

plt.title("Sales by Store")
plt.xlabel("Store Number")
plt.ylabel("Total Sales")

plt.show()