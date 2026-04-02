import streamlit as st
import pandas as pd

# Title
st.title("Sales Dashboard")
st.subheader("Filter and visualize sales data")

# Data
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Shoes", "Watch"],
    "Category": ["Electronics", "Electronics", "Electronics", "Fashion", "Fashion"],
    "Sales": [1000, 800, 400, 300, 200]
}

df = pd.DataFrame(data)

# Sidebar filter
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

# Filtered data
filtered_df = df[df["Category"] == category]

# Show table
st.dataframe(filtered_df)

# Line chart
st.line_chart(filtered_df.set_index("Product")["Sales"])