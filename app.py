import streamlit as st
import pandas as pd
import plotly.express as px
df = pd.read_csv(r"D:\VISUAL STUDIO PROJECTS\Final project\final_dashboard_data.csv")

st.title("Industrial Workforce Dashboard - India")

state = st.selectbox("Select State", df["state"].unique())

filtered = df[df["state"] == state]

fig = px.bar(
    filtered,
    x="business_category",
    y="total_workers",
    color="business_category",
    text="total_workers",

)

fig.update_layout(
    xaxis_title="Industry Category",
    yaxis_title="Total Workers",

)

fig.update_traces(textposition="outside")

st.plotly_chart(fig, use_container_width=True)

