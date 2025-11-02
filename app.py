import streamlit as st
import pandas as pd
import numpy as np
st.set_page_config(page_title="simple dashboard")

def load_data():
    np.random.seed(42)
    data={
        "date":pd.date_range("2023-1-2",periods=60),
        "region":["north","south","east","west"]*15,
        "product":["football","basketball","cricket"]*20,
        "revenue":np.random.randint(500,3000,60),
        "units sold":np.random.randint(20,100,60)
    }
    return pd.DataFrame(data)
df=load_data()
#st.dataframe(df)

st.sidebar.header("filters")
region_filter=st.sidebar.multiselect("select the region",df["region"].unique(),default=df["region"].unique())
product_filter=st.sidebar.multiselect("select product",df["product"].unique(),default=df["product"].unique())
filtered_df=df[df["region"].isin(region_filter) & df["product"].isin(product_filter)]

st.title("simple dashboard")
total_revenue=filtered_df["revenue"].sum()
total_units=filtered_df["units sold"].sum()
avg_units=round(filtered_df["units sold"].mean())
col1,col2,col3=st.columns(3)
col1.metric("total revenue",f"rs {total_revenue}")
col2.metric("total units",f"{total_units}")
col3.metric("avg units",f"{avg_units}")
st.markdown("......")
st.subheader("revenue by product")
revenue_chart=filtered_df.groupby("product")["revenue"].sum()
st.bar_chart(revenue_chart)