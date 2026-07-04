
import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\HP\OneDrive\Documents\store_sales.csv")

# Title
st.title("Store Sales Dashboard")

# Basic Metrics
st.write("Total Sales:", df["sales"].sum())
st.write("Average Sales:", df["sales"].mean())
st.write("Highest Sale:", df["sales"].max())
st.write("Lowest Sale:", df["sales"].min())

# Best Store
best_store = df.groupby("store")["sales"].sum().idxmax()
best_sales = df.groupby("store")["sales"].sum().max()

st.write("Best Performing Store:", best_store)
st.write("Best Store Sales:", best_sales)

# Sales by Store Chart
st.subheader("Sales by Store")
store_sales = df.groupby("store")["sales"].sum()
st.bar_chart(store_sales)

# Promotion Analysis
st.subheader("Average Sales by Promotion")
promo_sales = df.groupby("promo")["sales"].mean()
st.bar_chart(promo_sales)

# Holiday Analysis
st.subheader("Average Sales by Holiday")
holiday_sales = df.groupby("holiday")["sales"].mean()
st.bar_chart(holiday_sales)