import streamlit as st
import pandas as pd

# create a dataframe
data = {'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35],
        'Salary': [50000, 60000, 70000]}
df = pd.DataFrame(data)

# display the dataframe
st.write('Original Dataframe:', df)

# let the user select which row to delete
row_to_delete = st.selectbox('Select a row to delete:', df.index)

# delete the selected row using the `del` keyword
del df.loc[row_to_delete]

# display the updated dataframe
st.write('Updated Dataframe:', df)