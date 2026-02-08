import streamlit as st
import pandas as pd
df = pd.read_csv('train_cleaned.csv')
st.set_page_config(layout="wide")
st.title("🏪 Sales Dashboard - RESUME PROJECT")
st.markdown("**9,800 → 8,655 rows | 11.7% outliers removed**")
col1, col2, col3 = st.columns(3)
col1.metric("Records Analyzed", len(df))
col2.metric("Total Sales", f"${df['Sales'].sum():,.0f}")
col3.metric("Cleaning Impact", "11.7% ↓")
st.bar_chart(df.groupby('Ship Mode')['Sales'].sum())
