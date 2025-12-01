import pandas as pd 
import os
from PIL import Image
from pathlib import Path
import streamlit as st 
import pickle
import streamlit_authenticator as stauth
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from Data_Extraction import *
from st_aggrid import AgGrid
import shutil
from datetime import datetime
import datetime
import openpyxl
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.utils import get_column_letter

class SessionState:
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)


default_path = os.getcwd()
image=Image.open(default_path+"/AVL.png")


st.set_page_config(page_title="Dashboard for BOM",layout="wide")

# --- USER AUTHENTICATION ---
names     = ["AVLBigData"]
usernames = ["AVLBigdata"]

file_path = Path(__file__).parent / "hashed_pw.pkl"
with file_path.open("rb") as file:
    hashed_passwords = pickle.load(file)

authenticator = stauth.Authenticate(names, usernames, hashed_passwords,"sss","wwww",cookie_expiry_days=0)
   

name, authentication_status, username = authenticator.login("Login","main")

if authentication_status == False:
    st.error("Username/password is incorrect")

if authentication_status == None:
    st.warning("Please enter your username and password")

if authentication_status == True:
    ct = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    st.header('Dashboard for BOM')  
    image = Image.open(default_path+"\AVL.png")
    st.sidebar.image(image,width = 250)
    st.sidebar.title(f"Welcome {name}")
    authenticator.logout("Logout", "sidebar")

    nav =st.sidebar.radio("Navigation",["Home","Combined","Electrical BOM","Summary services","Overall Summary"])

    if nav == "Home":
        
        uploaded_file = st.file_uploader("Choose a BOM file for analysis")

        if uploaded_file is not None:
            st.session_state["uploaded_file"] = uploaded_file
            ct = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
            data_c =pd.read_excel(uploaded_file,sheet_name='Combined')
            data_E =pd.read_excel(uploaded_file,sheet_name='Electrical BOM',header=1)
            data_SS=pd.read_excel(uploaded_file,sheet_name='Summary_Services',header=1)

            # data_c=data_c.replace(np.nan, '', regex=True)
            # data_E=data_E.replace(np.nan, '', regex=True)
            # data_SS=data_SS.replace(np.nan, '', regex=True)
            

           
            st.session_state['data_c'] = data_c
            st.session_state['data_E'] = data_E
            st.session_state['data_SS'] = data_SS
        
                

    if nav == "Combined":

        data_c=st.session_state['data_c'] 
        st.markdown("<h1 style='text-align: center; color: Black;'>Combined</h1>", unsafe_allow_html=True)  
        data_c=st.experimental_data_editor(data_c,height=1000, width=2000)

        row_index = st.number_input("Enter row index:", value=0, min_value=0, max_value=len(data_c)+10, step=1)
        column_name = st.selectbox("Select column to edit:", options=data_c.columns.tolist())
        

        new_value = st.text_input("Enter new value:", "")
        row_to_delete = st.selectbox('Select a row to delete:', data_c.index)

        if st.button('Delete'):
            data_c = data_c.drop(row_to_delete)
            st.session_state['data_c']=data_c

            
        if st.button("Save changes"):
            data_c.loc[row_index, column_name] = new_value
            st.session_state['data_c']=data_c
            workbook = openpyxl.load_workbook('C:\Data_Science\BOM_Automation\BOM\BOM.xlsx')
            sheet = workbook['Combined']

            # Define the row and column where you want to start writing the data
            start_row = 1
            start_column = 1
            
            # Write the data frame to the selected sheet
            for row in range(len(data_c)):
                for col in range(len(data_c.columns)):
                    cell = sheet.cell(row=start_row+row, column=start_column+col)
                    cell.value = data_c.iloc[row, col]

            workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM.xlsx')
        st.session_state['data_c']=data_c
        st.success("Changes saved!")



        

    if nav == "Electrical BOM":

        data_E = st.session_state['data_E']

        st.markdown("<h1 style='text-align: center; color: Black;'>Electrical BOM</h1>", unsafe_allow_html=True)
        
        data_E=st.experimental_data_editor(data_E,height=500, width=2000)

        row_index = st.number_input("Enter row index:", value=0, min_value=0, max_value=len(data_E)+10, step=1)
        column_name = st.selectbox("Select column to edit:", options=data_E.columns.tolist())
        

        new_value = st.text_input("Enter new value:", "")
        row_to_delete = st.selectbox('Select a row to delete:', data_E.index)

        if st.button('Delete'):
            data_E = data_E.drop(row_to_delete)
            st.session_state['data_E']=data_E

            
        if st.button("Save changes"):
            data_E.loc[row_index, column_name] = new_value
            st.session_state['data_E']=data_E
            workbook = openpyxl.load_workbook('C:\Data_Science\BOM_Automation\BOM\BOM.xlsx')
            sheet = workbook['Electrical BOM']

            # Define the row and column where you want to start writing the data
            start_row = 1
            start_column = 1
            
            # Write the data frame to the selected sheet
            for row in range(len(data_E)):
                for col in range(len(data_E.columns)):
                    cell = sheet.cell(row=start_row+row, column=start_column+col)
                    cell.value = data_E.iloc[row, col]

            workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM.xlsx')
            
        st.success("Changes saved!")

        st.session_state['data_E']=data_E
        st.success("Changes saved!")

    if nav == "Summary services":
        
        data_SS=st.session_state['data_SS']

        st.markdown("<h1 style='text-align: center; color: Black;'>Summary Services</h1>", unsafe_allow_html=True)
        
        data_SS=st.experimental_data_editor(data_SS,height=500, width=2000)

        row_index = st.number_input("Enter row index:", value=0, min_value=0, max_value=len(data_SS)+10, step=1)
        column_name = st.selectbox("Select column to edit:", options=data_SS.columns.tolist())
        

        new_value = st.text_input("Enter new value:", "")
        row_to_delete = st.selectbox('Select a row to delete:', data_SS.index)
        if st.button('Delete'):
            data_SS = data_SS.drop(row_to_delete)
            st.session_state['data_SS']=data_SS

            
        if st.button("Save changes"):
            data_SS.loc[row_index, column_name] = new_value
            st.session_state['data_SS']=data_SS
            workbook = openpyxl.load_workbook('C:\Data_Science\BOM_Automation\BOM\BOM.xlsx')
            sheet = workbook['Summary_Services']

            # Define the row and column where you want to start writing the data
            start_row = 3
            start_column = 1
            
            # Write the data frame to the selected sheet
            for row in range(len(data_SS)):
                for col in range(len(data_SS.columns)):
                    cell = sheet.cell(row=start_row+row, column=start_column+col)
                    cell.value = data_SS.iloc[row, col]

            workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM.xlsx')
        st.session_state['data_SS']=data_SS
        st.success("Changes saved!")


    if nav == "Overall Summary":

        
        data_c=st.session_state['data_c'] 
        data_E = st.session_state['data_E']
        data_SS=st.session_state['data_SS']

        st.markdown("<h1 style='text-align: center; color: Black;'>Summary</h1>", unsafe_allow_html=True) 

        col1, col2= st.columns(2)

        with col1:
            project=st.text_input("Project", "4 x PCDs (B#14)")
            
         
        with col2:
            offerno=st.text_input("Offer No", "xxxxxxx")

        col1_, col2_= st.columns(2)

        with col1:
            cus=st.text_input("Customer", "MSIL, Rohtak")
            
        with col2:
            date=st.text_input("Date of Offer", "23.07.2021")

        col1__, col2__= st.columns(2)

        with col1:
            testbed=st.text_input("No. of Test Beds", "04 (02 in phase I and rest in phase II)")
            
        with col2:
            rev=st.text_input("Revision", "08")

        

        st.markdown("<h1 style='text-align: center; color: Black;'>Test Bed Utilities</h1>", unsafe_allow_html=True) 
        df1,df2=summary(data_E,data_c,data_SS)
        df2=df2.replace(np.nan, '', regex=True)        

        pd.set_option('display.max_columns', None)
        pd.set_option('display.max_rows', None)
        df1=st.experimental_data_editor(df1,height=1000, width=2000)
        st.markdown("<h1 style='text-align: center; color: Black;'>Services</h1>", unsafe_allow_html=True) 
        st.experimental_data_editor(df2,height=250, width=2000)
        order=['Description','UOM','Qty','Optimised Cost','%contributor','Optimization Remarks']
        df1 = df1.reindex(columns=order)
        

        if st.button("Save changes"):
            
            
            workbook = openpyxl.load_workbook('C:\Data_Science\BOM_Automation\BOM\BOM.xlsx')

            # Select the sheet where you want to write the data
            sheet = workbook['Summary']

            # Define the row and column where you want to start writing the data
            start_row = 10
            start_column = 5
           
            # Write the data frame to the selected sheet
            for row in range(len(df1)):
                for col in range(len(df1.columns)):
                    cell = sheet.cell(row=start_row+row, column=start_column+col)
                    cell.value = df1.iloc[row, col]

            cell_1 = sheet['F4']
            cell_2 = sheet['F5']
            cell_3 = sheet['F6']
            cell_4 = sheet['I4']
            cell_5 = sheet['I5']
            cell_6 = sheet['I6']


            # Set the value of the cell
            cell_1.value=project
            cell_2.value=cus
            cell_3.value=testbed
            cell_4.value=offerno
            cell_5.value=date
            cell_6.value=rev


            # Save the changes to the workbook
            workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM.xlsx')

            # # Select the sheet where you want to write the data
            # sheet = workbook['Combined']

            # # Define the row and column where you want to start writing the data
            # start_row = 1
            # start_column = 1
            
            # # Write the data frame to the selected sheet
            # for row in range(len(data_c)):
            #     for col in range(len(data_c.columns)):
            #         cell = sheet.cell(row=start_row+row, column=start_column+col)
            #         cell.value = data_c.iloc[row, col]

            # workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM_{}.xlsx'.format(ct))

            # sheet = workbook['Electrical BOM']

            # start_row = 1
            # start_column = 1
            
            # # Write the data frame to the selected sheet
            # for row in range(len(data_E)):
            #     for col in range(len(data_E.columns)):
            #         cell = sheet.cell(row=start_row+row, column=start_column+col)
            #         cell.value = data_c.iloc[row, col]

            # workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM_{}.xlsx'.format(ct))

            # sheet = workbook['Summary_Services']

            # start_row = 3
            # start_column = 1
            
            # # Write the data frame to the selected sheet
            # for row in range(len(data_SS)):
            #     for col in range(len(data_SS.columns)):
            #         cell = sheet.cell(row=start_row+row, column=start_column+col)
            #         cell.value = data_c.iloc[row, col]

            # workbook.save('C:\Data_Science\BOM_Automation\BOM\output\BOM_{}.xlsx'.format(ct))





            st.success("Changes saved!")


    if nav == "Pareto":
        data_c=st.session_state['data_c'] 
        st.markdown("<h1 style='text-align: center; color: Black;'>Pareto</h1>", unsafe_allow_html=True)
        
        dfP = data_c
        dfP = dfP[["Item Name","Total Cost Price"]]
        dfP=dfP.groupby(['Item Name']).sum().reset_index()
        dfP=dfP.rename(columns={"Item Name":"component name","Total Cost Price":"total value- INR"})
        
        dfP["Lakhs"] = dfP["total value- INR"]/100000
        dfP["%Contribution"]=((dfP['Lakhs'] / dfP['Lakhs'].sum()) * 100).round(1)

        dfP = dfP.sort_values(by = 'Lakhs',ascending = False).reset_index().drop("index",axis=1)


        col1, col2= st.columns([2,3])
        with col1:

            st.experimental_data_editor(dfP,width=400,height=5000)
            dfP["cumpercentage"] = dfP["Lakhs"].cumsum()/dfP["Lakhs"].sum()*100

        with col2:

            fig = make_subplots(specs=[[{"secondary_y": True}]])

            # Add traces
            fig.add_trace(
                go.Bar(x=dfP["component name"], y=dfP['Lakhs'],name="Distribution of components"),
                secondary_y=False,
            )

            fig.add_trace(
                
                go.Line(x=dfP["component name"], y=dfP['cumpercentage'],line_color='orange',name="Pareto line"),
                secondary_y=True,
            )

            # Add figure title
            fig.update_layout(
                title_text="Pareto graph",height=1000, width=1500
            )

            # Set x-axis title
            fig.update_xaxes(title_text="component name")

            # Set y-axes titles
            fig.update_yaxes(title_text="INR in Lakhs", secondary_y=False)
            fig.update_yaxes(title_text="Percentage", secondary_y=True)

           
                        
            st.plotly_chart(fig)
    

        


            
            
        
        
            
            
