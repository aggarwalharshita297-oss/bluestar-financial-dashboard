import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Blue Star Financial Dashboard", layout="wide")
df = pd.read_csv("company_financials_clean.csv")

st.title("📊 Financial Dashboard: Blue Star")

# KPI Cards
c1, c2, c3 = st.columns(3)
c1.metric("Latest Sales (₹ Cr)", f"{df['Sales'].iloc[-1]:,.0f}")
c2.metric("Latest Net Profit (₹ Cr)", f"{df['Net_Profit'].iloc[-1]:,.0f}")
c3.metric("Latest OPM %", f"{df['OPM_Percent'].iloc[-1]:.1f}%")

st.subheader("Sales & Net Profit Trend")
fig1, ax1 = plt.subplots()
ax1.plot(df['Period'], df['Sales'], marker='o', label='Sales')
ax1.plot(df['Period'], df['Net_Profit'], marker='o', label='Net Profit')
plt.xticks(rotation=45); ax1.legend()
st.pyplot(fig1)

st.subheader("Operating Profit Margin %")
fig2, ax2 = plt.subplots()
ax2.bar(df['Period'], df['OPM_Percent'], color='teal')
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("Net Profit by Profit Trend")
fig3, ax3 = plt.subplots()
df.boxplot(column='Net_Profit', by='Profit_Trend', ax=ax3)
plt.suptitle('')
st.pyplot(fig3)

st.subheader("Model Comparison")
results = pd.DataFrame({
    'Model': ['Logistic Regression', 'Decision Tree'],
    'Accuracy': [0.75, 0.70]  # replace with your actual values from Colab
})
st.table(results)
st.caption("Note: small sample size limits reliability of model accuracy.")
