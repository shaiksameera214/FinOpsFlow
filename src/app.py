import streamlit as st
import duckdb
import pandas as pd

st.set_page_config(
    page_title="FinOpsFlow Dashboard",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ FinOpsFlow")
st.subheader("Cloud Cost Analytics Dashboard")

# Connect to database
connection = duckdb.connect(
    "database/finops.duckdb",
    read_only=True
)

# Get billing data
df = connection.execute("""
SELECT * FROM cloud_billing
""").df()

connection.close()

# Key metrics
total_cost = df["cost"].sum()
total_customers = df["customer_name"].nunique()
total_providers = df["cloud_provider"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Cloud Cost", f"${total_cost:,.2f}")
col2.metric("Total Customers", total_customers)
col3.metric("Cloud Providers", total_providers)

# Provider analysis
st.subheader("Cloud Provider Cost Analysis")

provider_data = df.groupby("cloud_provider")["cost"].sum()
st.bar_chart(provider_data)

# Customer analysis
st.subheader("Customer-wise Cost Analysis")

customer_data = df.groupby("customer_name")["cost"].sum()
st.bar_chart(customer_data)

# Daily analysis
st.subheader("Daily Cloud Cost Analysis")

df["billing_date"] = pd.to_datetime(df["billing_date"])

daily_data = df.groupby("billing_date")["cost"].sum()
st.line_chart(daily_data)

# Billing records
st.subheader("Billing Records")
st.dataframe(df, use_container_width=True)

st.success("FinOpsFlow Dashboard Loaded Successfully!")