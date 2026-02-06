import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")

st.title("E-commerce Sales Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("Sales Data.csv")
    df.drop(columns=['Unnamed: 0'], inplace=True)
    df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    df.dropna(subset=['Order Date'], inplace=True)
    df['Month'] = df['Order Date'].dt.month
    df['Hour'] = df['Order Date'].dt.hour
    return df

df = load_data()

st.sidebar.header("Filters")
selected_city = st.sidebar.multiselect("Select City", df['City'].unique(), default=df['City'].unique())
filtered_df = df[df['City'].isin(selected_city)]

st.subheader("Top 10 Most Ordered Products")
top_products = filtered_df['Product'].value_counts().head(10)
fig1, ax1 = plt.subplots()
sns.barplot(x=top_products.values, y=top_products.index, ax=ax1)
st.pyplot(fig1)

st.subheader("Number of Orders by City")
top_cities = filtered_df['City'].value_counts()
fig2, ax2 = plt.subplots()
sns.barplot(x=top_cities.index, y=top_cities.values, ax=ax2)
plt.xticks(rotation=45)
st.pyplot(fig2)

st.subheader("Orders Distribution by Hour")
orders_per_hour = filtered_df['Hour'].value_counts().sort_index()
fig3, ax3 = plt.subplots()
sns.lineplot(x=orders_per_hour.index, y=orders_per_hour.values, marker='o', ax=ax3)
st.pyplot(fig3)

st.subheader("Total Sales by Month")
monthly_sales = filtered_df.groupby('Month')['Sales'].sum()
fig4, ax4 = plt.subplots()
sns.barplot(x=monthly_sales.index, y=monthly_sales.values, ax=ax4)
st.pyplot(fig4)
