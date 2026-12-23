import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="the layout")

left, right= st.columns(2)
left.metric("online", 11)
right.metric("offline", 1)

st.sidebar.title("Filters")
region = st.sidebar.selectbox("Country", ["Argentina", "Brazil", "Spain"])



tab1, tab2 = st.tabs(["Overview", "Details"])
tab1.write("Summary goes here.")
tab2.write("Detailed data goes here.")



with st.expander("Advanced options"):
    st.write("Extra settings that most people will not need to see.")



chart_data = pd.DataFrame({"overall_rating": [6, 8, 10]}, index=["Kemps", "Maradona", "Messi"])
st.bar_chart(chart_data)



st.button("click me for Messi", key="click_left")
st.button("click me for Messi", key="click_right")



@st.cache_data
def slow_load(n):
    time.sleep(1)    
    return pd.DataFrame({"x": range(n)})

df = slow_load(5)     
st.dataframe(df)



@st.cache_data
def refresh_feed():
    return pd.DataFrame({"Messi": ["9.8/10"], "Maradona": ["9.9/10"]})

st.dataframe(refresh_feed())

env_col1, env_col2 = st.columns(2)                                                # IT
env_col1.metric("Goals", 2)
env_col2.metric("Assists", 1)



