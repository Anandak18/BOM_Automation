import pandas as pd
import streamlit as st

df = pd.read_csv(r"C:\Users\U21T28\Desktop\iris_csv.csv")

st.dataframe(df)

