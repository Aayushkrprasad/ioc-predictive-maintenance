import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="IOC Predictive Maintenance Dashboard",
    layout="wide"
)

st.title("🏭 IOC Predictive Maintenance Dashboard")

# Load Data
df = pd.read_csv("data/refinery_dataset.csv")

# Equipment Selection
equipment = st.selectbox(
    "Select Equipment",
    df["Equipment_ID"].unique()
)

filtered_df = df[df["Equipment_ID"] == equipment]

# Metrics
st.subheader("Equipment Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Equipment", equipment)
col2.metric("Type", filtered_df["Equipment_Type"].iloc[0])
col3.metric(
    "Failures",
    int(filtered_df["Machine failure"].sum())
)

# Temperature Chart
fig1 = px.line(
    filtered_df.head(100),
    y="Process temperature [K]",
    title="Process Temperature"
)

st.plotly_chart(fig1, use_container_width=True)

# Pressure Chart
fig2 = px.line(
    filtered_df.head(100),
    y="Pressure",
    title="Pressure"
)

st.plotly_chart(fig2, use_container_width=True)

# Flow Rate Chart
fig3 = px.line(
    filtered_df.head(100),
    y="Flow_Rate",
    title="Flow Rate"
)

st.plotly_chart(fig3, use_container_width=True)

# Failure Distribution
st.subheader("Failure Distribution")

st.bar_chart(
    filtered_df["Machine failure"].value_counts()
)