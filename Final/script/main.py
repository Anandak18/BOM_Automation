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

    st.header('Dashboard for BOM')  
    image = Image.open(default_path+"\AVL.png")
    st.sidebar.image(image,width = 250)
    st.sidebar.title(f"Welcome {name}")
    authenticator.logout("Logout", "sidebar")

    nav =st.sidebar.radio("Navigation",["Summary","Package_Contributions","Pereto","Input Sheets","Combined","Parameters"])

    if nav == "Summary":

        st.markdown("<h1 style='text-align: center; color: Black;'>Summary</h1>", unsafe_allow_html=True) 

        col1, col2= st.columns(2)

        with col1:
            st.text_input("Project", "4 x PCDs (B#14)")
            
        
        with col2:
            st.text_input("Offer No", "xxxxxxx")

        col1_, col2_= st.columns(2)

        with col1:
            st.text_input("Customer", "MSIL, Rohtak")
            
        with col2:
            st.text_input("Date of Offer", "23.07.2021")

        col1__, col2__= st.columns(2)

        with col1:
            st.text_input("No. of Test Beds", "04 (02 in phase I and rest in phase II)")
            
        with col2:
            st.text_input("Revision", "08")

        st.markdown("<h1 style='text-align: center; color: Black;'>Test Bed Utilities</h1>", unsafe_allow_html=True) 

        
        df_TBU=pd.read_excel(r'C:\Data_Science\BOM_Automation\script\Process.xlsx',sheet_name='TBU')
        df_TBU = df_TBU.replace(np.nan, '', regex=True)
        st.experimental_data_editor(df_TBU,width=1000,height=900)


        st.markdown("<h1 style='text-align: center; color: Black;'>Services</h1>", unsafe_allow_html=True) 
        df_services=pd.read_excel(r'C:\Data_Science\BOM_Automation\script\Process.xlsx',sheet_name='Services')
        df_services = df_services.replace(np.nan, '', regex=True)
        st.experimental_data_editor(df_services,width=1000,height=250)

    if nav == "Package_Contributions":
        st.markdown("<h1 style='text-align: center; color: Black;'>Package Contribution</h1>", unsafe_allow_html=True) 

        dfPC_1= pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name='PC-1')
        dfPC_1["Percentage"]= (dfPC_1['Sum of Total Cost Price'] / dfPC_1['Sum of Total Cost Price'].sum()) * 100

        dfPC_2= pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name='PC-2')
        dfPC_2["Percentage"]= (dfPC_2['Sum of Total Cost Price'] / dfPC_2['Sum of Total Cost Price'].sum()) * 100

        dfPC_3= pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name='PC-3')
        dfPC_3["Percentage"]= (dfPC_3['Sum of Total Cost Price'] / dfPC_3['Sum of Total Cost Price'].sum()) * 100

        dfPC_4= pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name='PC-4')
        dfPC_4["Percentage"]=(dfPC_4['Sum of Total Cost Price'] / dfPC_4['Sum of Total Cost Price'].sum()) * 100


        col1, col2= st.columns(2)

        with col1:
            st._legacy_dataframe(dfPC_1)
            
        with col2:
            fig = px.bar(dfPC_1, x = "Row Labels", y = "Sum of Total Cost Price")
            fig.update_layout(height=250, width=500, title_text="Contribution graph")
            st.plotly_chart(fig)

        col1_, col2_= st.columns(2)

        with col1_:
            st.experimental_data_editor(dfPC_2)
            
        with col2_:
            fig1 = px.bar(dfPC_2, x = "Row Labels", y = "Sum of Total Cost Price")
            fig1.update_layout(height=250, width=500, title_text="Contribution graph")
            st.plotly_chart(fig1)

        col1_1, col2_1= st.columns(2)

        with col1_1:
            st.experimental_data_editor(dfPC_3)
            
        with col2_1:
            fig2 = px.bar(dfPC_3, x = "Row Labels", y = "Sum of Total Cost Price")
            fig2.update_layout(height=250, width=500, title_text="Contribution graph")
            st.plotly_chart(fig2)

        col1_2, col2_2= st.columns(2)

        with col1_2:
            st._legacy_dataframe(dfPC_4)
            
        with col2_2:
            fig3 = px.bar(dfPC_4, x = "Row Labels", y = "Sum of Total Cost Price")
            fig3.update_layout(height=250, width=500, title_text="Contribution graph")
            st.plotly_chart(fig3)

    if nav == "Pereto":

        col1, col2= st.columns([1,2])
        with col1:
            st.markdown("<h1 style='text-align: center; color: Black;'>Pareto</h1>", unsafe_allow_html=True)
            df_Per=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name='Pereto')
            df_Per["Lakhs"]=df_Per["total value- INR"]/100000
            df_Per = df_Per.sort_values(by = 'Lakhs',ascending = False)
            df_Per = df_Per.reset_index().drop('index',axis=1)

            df_Per_=df_Per[["component name","Lakhs"]]
            df_Per_=df_Per_.set_index("component name")
            df_Per_["cumpercentage"] = df_Per_["Lakhs"].cumsum()/df_Per["Lakhs"].sum()*100
            st.experimental_data_editor(df_Per,width=400,height=5000)

        with col2:

            fig = make_subplots(specs=[[{"secondary_y": True}]])

            # Add traces
            fig.add_trace(
                go.Bar(x=df_Per["component name"], y=df_Per['Lakhs'],name="Distribution of components"),
                secondary_y=False,
            )

            fig.add_trace(
                go.Line(x=df_Per["component name"], y=df_Per_['cumpercentage'],line_color='orange',name="Pareto line"),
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
    
    if nav == "Input Sheets":
        st.markdown("<h1 style='text-align: center; color: Black;'>CHILLED WATER SYSTEM (NEGATIVE)</h1>", unsafe_allow_html=True) 
        col1,col2,col3= st.columns(3)

        with col1:
            st.header("General")
            df1_ips_1=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CWSN_G")
            df1_ips_1=df1_ips_1.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df1_ips_1)

        with col2:
            st.header("Distribution")
            df1_ips_2=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CWSN_D")
            df1_ips_2=df1_ips_2.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df1_ips_2)

        with col3:
            st.header("INSIDE TEST CELL")
            df1_ips_3=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CWSN_ITC")
            df1_ips_3=df1_ips_3.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df1_ips_3)

        st.markdown("<h1 style='text-align: center; color: Black;'>COMPRESSED AIR SYSTEM</h1>", unsafe_allow_html=True) 

        col1_,col2_= st.columns(2)

        with col1_:
            st.header("General")
            df2_ips_1=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CAS_G")
            df2_ips_1=df2_ips_1.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df2_ips_1)

        with col2_:
            st.header("Distribution")
            df2_ips_2=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CAS_D")
            df2_ips_2=df2_ips_2.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df2_ips_2)

        st.markdown("<h1 style='text-align: center; color: Black;'>CHILLED WATER SYSTEM (POSITIVE)</h1>", unsafe_allow_html=True) 
        col1__,col2__,col3__= st.columns(3)

        with col1__:
            st.header("General")
            df3_ips_1=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CWSP_G")
            df3_ips_1=df3_ips_1.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df3_ips_1)

        with col2__:
            st.header("Distribution")
            df3_ips_2=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CWSP_D")
            df3_ips_2=df3_ips_2.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df3_ips_2)

        with col3__:
            st.header("INSIDE TEST CELL")
            df3_ips_3=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="IP_CWSP_ITC")
            df3_ips_3=df3_ips_3.dropna(how='all').reset_index().drop("index",axis=1)
            st.experimental_data_editor(df3_ips_3)

    if nav == "Combined":

        st.markdown("<h1 style='text-align: center; color: Black;'>Combined Sheet</h1>", unsafe_allow_html=True) 
        dfc=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="Combined")
        st.experimental_data_editor(dfc,height=1000)

    
        

    if nav == "Parameters":

        st.markdown("<h1 style='text-align: center; color: Black;'>Parameters</h1>", unsafe_allow_html=True)

        col1,col2,col3= st.columns([2,1,1])

        with col1:
            st.header("Classification of Equipment")
            dfP_1=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="Parameters_1")
            st.experimental_data_editor(dfP_1)

        with col2:
            st.header("Currency convertion")
            dfP_2=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="Parameters_2")
            st.experimental_data_editor(dfP_2)

        with col3:
            st.header("Density Values")
            dfP_3=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="Parameters_4")
            st.experimental_data_editor(dfP_3)

        col1_,col2_= st.columns(2)
        
        with col2_:
            st.header("Item Category")
            dfP_1_=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="Parameters_3")
            st.experimental_data_editor(dfP_1_)

        with col1_:
            st.header("Measurements")
            dfP_3_=pd.read_excel(r"C:\Data_Science\BOM_Automation\script\Process.xlsx",sheet_name="Parameters_6")
            st.experimental_data_editor(dfP_3_)



          

        



        

        




        










         






