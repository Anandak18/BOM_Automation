import psycopg2
import streamlit as st
import pandas as pd
import os
from PIL import Image
from pathlib import Path
from streamlit_option_menu import option_menu
import pickle
import streamlit_authenticator as stauth
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from st_aggrid import AgGrid
import shutil
from datetime import datetime
import datetime
import openpyxl
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.utils import get_column_letter
from st_aggrid import GridOptionsBuilder, AgGrid, GridUpdateMode, DataReturnMode
from config import *
import time
import base64
# import pdfkit
import xlsxwriter
from PIL import Image
import matplotlib.pyplot as plt
import io
import tempfile

default_path = os.getcwd()



st.set_page_config(page_title="Sales Bid Dashboard App",layout="wide")
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            </style>
            """

st.markdown(hide_streamlit_style, unsafe_allow_html=True) 
container=st.container()
container.image("https://cdn.motor1.com/images/mgl/vMeWK/s3/avl-logo.jpg",width=200)

st.markdown("<h1 style='text-align: center; color: black;'>SALES BID DASHBOARD  </h1>", unsafe_allow_html=True)
##st.markdown("<h1 style='text-align: center; text-shadow: 2px 2px 4px #0000FF;'>SALES BID DASHBOARD</h1>", unsafe_allow_html=True)







custom_css = {
    ".ag-paging-panel": {"align-items": "baseline",
    "display": "flex"}
    }


    
conn = psycopg2.connect(
            database="BOM_Automation",
            user="postgres",
            password="admin",
            host="localhost",
            port="5432"
        )
    

cur= conn.cursor()

if 'submitted' not in st.session_state:
    st.session_state['submitted'] = ''
if 'Analyzergasextraction' not in st.session_state:
    st.session_state['Analyzergasextraction'] = 0
if 'Sealing' not in st.session_state:
    st.session_state['Sealing'] = 0
if 'misc' not in st.session_state:
    st.session_state['misc'] = 0
if 'bms' not in st.session_state:
    st.session_state['bms'] = 0
if 'cfs_remark' not in st.session_state:
    st.session_state['cfs_remark'] = ''
if 'twds_remark' not in st.session_state:
    st.session_state['twds_remark'] = ''
if 'cads_remark' not in st.session_state:
    st.session_state['cads_remark'] = ''
if 'hvac_remark' not in st.session_state:
    st.session_state['hvac_remark'] = ''
if 'ps_remark' not in st.session_state:
    st.session_state['ps_remark'] = ''
if 'ghs_remark' not in st.session_state:
    st.session_state['ghs_remark'] = ''
if 'cpds_remark' not in st.session_state:
    st.session_state['cpds_remark'] = ''
if 'ss_age' not in st.session_state:
    st.session_state['ss_age'] = ''
if 'ees_remark' not in st.session_state:
    st.session_state['ees_remark'] = ''
if 'tc_remark' not in st.session_state:
    st.session_state['tc_remark'] = ''
if 'srs_remark' not in st.session_state:
    st.session_state['srs_remark'] = ''
if 'seal_remark' not in st.session_state:
    st.session_state['seal_remark'] = ''
if 'misc_remark' not in st.session_state:
    st.session_state['misc_remark'] = ''
if 'bms_remark' not in st.session_state:
    st.session_state['bms_remark'] = ''
if 'ext_war' not in st.session_state:
    st.session_state['ext_war'] = 0
if 'mat_han' not in st.session_state:
    st.session_state['mat_han'] = 0
if 'ins_comm' not in st.session_state:
    st.session_state['ins_comm'] = 0
if 'ins' not in st.session_state:
    st.session_state['ins'] = 0
if 'site_proj' not in st.session_state:
    st.session_state['site_proj'] = 0
if 'engg_services_remark' not in st.session_state:
    st.session_state['engg_services_remark'] = ''
if 'prev_main_remark' not in st.session_state:
    st.session_state['prev_main_remark'] = ''
if 'ext_war_remark' not in st.session_state:
    st.session_state['ext_war_remark'] = ''
if 'mat_han_remark' not in st.session_state:
    st.session_state['mat_han_remark'] = ''
if 'ins_comm_remark' not in st.session_state:
    st.session_state['ins_comm_remark'] = ''
if 'ins_remark' not in st.session_state:
    st.session_state['ins_remark'] = ''
if 'site_proj_remark' not in st.session_state:
    st.session_state['site_proj_remark'] = ''


# Count the number of occurrences of each status
df_Cd1=customer_definition()
status_counts = df_Cd1['Status'].value_counts()
# Create the pie chart
fig_pie = go.Figure(
    data=[go.Pie(
        labels=status_counts.index,
        values=status_counts.values,
        hole=0.5,
        textinfo='percent',
        textposition='inside',
        rotation=-45,
        marker=dict(colors=['#636EFA', '#EF553B']),
        hoverinfo='label+value',
        pull=[0.01, 0]
    )]
)

fig_pie.update_layout(
    title='Offer Status Distribution',
    title_font=dict(size=24),
    margin=dict(l=20, r=20, t=50, b=20)
)

# Create the bar graph
fig_bar = go.Figure(
    data=[go.Bar(
        x=status_counts.index,
        y=status_counts.values,
        marker=dict(color=['#636EFA', '#EF553B']),
        text=status_counts.values,
        textposition='auto'
    )]
)

fig_bar.update_layout(
    xaxis=dict(title='Status'),
    yaxis=dict(title='Count',tickformat='d', tickmode='array', tickvals=status_counts.values),
    title='No of Submitted and Under Process Offers',
    title_font=dict(size=24),
    showlegend=False
)

# Display the dashboard in Streamlit
col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(fig_pie)

with col2:
    st.plotly_chart(fig_bar)

# Create a copy of df_Cd2 with reset index
df_Cd2 = df_Cd1.copy()
df_Cd2.reset_index(drop=True, inplace=True)

# Create an Excel file in the specified directory
excel_file_path = 'C:\Data_Science\BOM_Automation\Sales_bid\file.xlsx'  # Specify the desired directory and file name

# Save the figures to temporary image files
with tempfile.TemporaryDirectory() as temp_dir:
    pie_image_path = temp_dir + '/pie_image.png'
    bar_image_path = temp_dir + '/bar_image.png'
    fig_pie.write_image(pie_image_path,engine='kaleido')
    fig_bar.write_image(bar_image_path,engine='kaleido')

    # Create an Excel file using xlsxwriter engine
    with pd.ExcelWriter(excel_file_path, engine='xlsxwriter') as writer:
        # Write the DataFrame to a new sheet named 'Project_details'
        df_Cd2.to_excel(writer, sheet_name='Project_details', index=False)
        # Insert the images into the Excel file
        workbook = writer.book
        worksheet_graphs = workbook.add_worksheet('Dashboard')
        worksheet_graphs.insert_image('A1', pie_image_path, {'x_scale': 0.8, 'y_scale': 0.8})
        worksheet_graphs.insert_image('J1', bar_image_path, {'x_scale': 0.8, 'y_scale': 0.8})

        # Save the Excel file
        writer.save()
    # Read the Excel file as bytes
    with open(excel_file_path, 'rb') as file:
        excel_data = file.read()
# Encode the Excel file as base64
b64 = base64.b64encode(excel_data).decode()
# Generate the download link
xlsm_name = 'Offer submission details.xlsx'
href = f'<a href="data:application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;base64,{b64}" download="{xlsm_name}">Click here to download the dashboard with project details</a>'
# Display the download link
st.markdown(href, unsafe_allow_html=True)
    
option1=st.selectbox(label='Choose the option to update customer project details',options=['View customer project Details','Update customer project Details', 'Delete customer project Details', 'Insert customer project Details'])

if option1=='View customer project Details':   
    df_Cd=customer_definition()
    df_Cd = df_Cd.sort_values('Offer_no', ascending=True)
    gd = GridOptionsBuilder.from_dataframe(df_Cd)
    gd.configure_pagination(enabled=True)
    gd.configure_default_column(editable=True)
    gd.configure_pagination(paginationAutoPageSize=True)
    gd.configure_selection(selection_mode="single", use_checkbox=True)
    gd.configure_grid_options(domLayout='normal')
    gridoptions = gd.build()
    grid_table=AgGrid(df_Cd,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,custom_css=custom_css,
                    allow_unsafe_jscode=True,theme='material')
    selection_row = grid_table['selected_rows']


    if selection_row:
        df11=pd.DataFrame(selection_row)
        Project=df11['Project'][0]
        Offer_no=df11['Offer_no'][0]
        Customer=df11['Customer'][0]
        Date_of_offer=df11['Date_of_offer'][0]
        No_of_Testbeds=df11['No_of_Testbeds'][0]
        Revision=df11['Revision'][0]
        Result=df11['Result'][0]
    
        
    if 'View customer project Details' and selection_row:
        nav = option_menu(menu_title='', options=["Combined","Electrical BOM","Summary services","Overall Summary","Download"], orientation="horizontal")
    
        
        if nav=="Combined":
                funct = st.selectbox(label="Select the changes", options = ['View Combined Table details','Update Combined Table details','Delete Combined Table details','Insert Combined Table details'])
                if funct=='View Combined Table details':
                    df_C=combined_data()
                    df_C = df_C.sort_values('SN', ascending=True)
                    gd = GridOptionsBuilder.from_dataframe(df_C)
                    # gd.configure_pagination(enabled=True)
                    gd.configure_default_column(editable=True)
                    gd.configure_pagination(paginationAutoPageSize=True)
                    gd.configure_selection(selection_mode="single", use_checkbox=True)
                    gd.configure_grid_options(domLayout='normal')
                    gridoptions = gd.build()
                    grid_table=AgGrid(df_C,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                    allow_unsafe_jscode=True,theme='material')
                    
                if funct=='Update Combined Table details':
                    df_C=combined_data()
                    df_C = df_C.sort_values('SN', ascending=True)
                    df_C = df_C.fillna(0)
                    gd = GridOptionsBuilder.from_dataframe(df_C)
                    # gd.configure_pagination(enabled=True)
                    gd.configure_default_column(editable=True)
                    gd.configure_pagination(paginationAutoPageSize=True)
                    gd.configure_selection(selection_mode="single", use_checkbox=True)
                    gd.configure_grid_options(domLayout='normal')
                    gridoptions = gd.build()
                    grid_table=AgGrid(df_C,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                    allow_unsafe_jscode=True,theme='material')
                    sel_row = grid_table["selected_rows"]

                    if sel_row:
                        dfn=pd.DataFrame(sel_row)
                        a1=dfn["SN"][0]
                        a2=dfn["TypeofFacility"][0]
                        a3=dfn["Area"][0]
                        a4=dfn["Testcell"][0]
                        a5=dfn["Package"][0]
                        a6=dfn["Application"][0]
                        a7=dfn["Item_Selection"][0]
                        a8=dfn["Optional"][0]
                        a9=dfn["Item_Name"][0]
                        a10=dfn["Specification"][0]
                        a11=dfn["Size_"][0]
                        a12=dfn["Category"][0]
                        a13=dfn["Make"][0]
                        a14=dfn["Model"][0]
                        a15=dfn["Qty"][0]
                        a16=dfn["TotalSetofQty"][0]
                        a17=dfn["TotalQty"][0]
                        a18=dfn["UnitRateSupply"][0]
                        a19=dfn["Discount"][0]
                        a20=dfn["UnitRateInst"][0]
                        a21=dfn["PurchaseFrom"][0]
                        a22=dfn["P_F_perc"][0]
                        a23=dfn["Freight_perc"][0]
                        a24=dfn["DiscountedAmount"][0]
                        a25=dfn["Custom"][0]
                        a26=dfn["Total_tax"][0]
                        a27=dfn["Packing_F_w"][0]
                        a28=dfn["Freight"][0]
                        a29=dfn["TotalLogistics"][0]
                        a30=dfn["UnitLandedCost"][0]
                        a31=dfn["TotalCostPrice"][0]
                        a32=dfn["Remarks_Pre_sales"][0]
                        a33=dfn["CommentsbySP"][0]
                        a34=dfn["Comments_2021_07_25"][0]
                        a35=dfn["Flange_Qty"][0]
                        a36=dfn["Totalflangeqty"][0]
                        a37=dfn["Unitcost"][0]
                        a38=dfn["Total"][0]
                        a39=dfn["GasketQty"][0]
                        a40=dfn["Unitcost_1"][0]
                        a41=dfn["TotalCost"][0]
                        a42=dfn["Nutboltqty"][0]
                        a43=dfn["Totalqty"][0]
                        a44=dfn["Unitcost_2"][0]
                        a45=dfn["Total_Cost_1"][0]
                        a46=dfn["Total_1"][0]
                        a47=dfn["Pipesurfacearea"][0]
                        a48=dfn["Paintpricepersqmtr"][0]
                        a49=dfn["Totalpaintprice"][0]
                        a50=dfn["ElbowQty"][0]
                        a51=dfn["UnitCost_"][0]
                        a52=dfn["TotalCost_"][0]
                        a53=dfn["Unitrateinstallation"][0]
                        a54=dfn["Totalinstallationcost"][0]
                        st.info("Kindly check and update all the columns as per type")
                        button_label = "Edit the data"
                        options_form = st.form(key='form2', clear_on_submit=True)
                        
                        SN=a1
                        TypeofFacility=options_form.selectbox("Enter Type of Facility",options=['G','T'],key='1') 
                        Area = options_form.text_input("Enter Area as Text",value=a3) 
                        Testcell = options_form.selectbox("Enter the Test Cell as Number",options=[0,1,2,3,4],key='2') 
                        Package = options_form.selectbox("Enter Package",options=['Chilled Water (Minus)', 'Cooling Water', 'Compressed air','Compressed Air', 'HVAC', 'Purging System', 'Pit Drain','Engine Exhaust System', 'Treated Water', 'Acoustics', 'Grating','Sliding rail', 'False Ceiling', 'Glycol filling system','Chilled Water (Positive)', 'Gas Handling System'],key='3') 
                        Application = options_form.selectbox("Enter Application",options=['Chiller Station', 'Filling Station', 'Buffer Station','Supply Pump Station', 'Return Pump Station', 'Main Header','Main Header Ring', 'TC- 1', 'TC- 2', 'TC- 3', 'TC- 4','TC- 5', 'PCD-1&2', 'PCD-1&2 + SR-1&2', 'Cooling Station','Terrace', 'Compressed air connection', 'Up to Air Receiver Tank','Booster arrangement', 'From Tank to TF','Fuel Supply Pneumatic System & Spares', 'Chilled & Cooling Water Pneumatic System', 'Spares','Exhaust High Temperature Valve', 'Pneumatic Valves Supply','SR Equipment Connection', 'AR Equipment Connection','TC Equipment Connection', 'TC- 1 Equipment Connection','TC- 2 Equipment Connection', 'TC- 3 Equipment Connection','TC- 4 Equipment Connection', 'CR Connection', 'Technical floor ventilation', 'Soak Room Purging', 'Soak Room Ventilation', 'Fresh AHU', 'Recirculation AHU', 'Gas rooms scavenging', 'Test cells purging', 'CVS blower', 'After dilution', 'Main Line', 'Humidifier make \nup water', 'Chiller make-up water connections', 'Walls', 'Ceiling', 'Condensate drain', 'Before dilution', 'MR + ER', 'Chequer Plate', 'Grating', 'Humidifier + Chiller + CT make \nup water','Chamber Humidifier + Chiller + CT make \nup water', 'ACS','Spare', 'Air Washer connections', 'Vehicle movement','CR Ceiling', 'Glycol line', 'Glycol water solution','Glycol water solution line', 'Treated water line','Calibration gas supply','Fittings for Gas Panels, Purge, and Vent','Emergency shutdown system', 'By-pass arrangement','Gas Alarm System', 'Gas Management System', 'Installation'],key='4')
                        Item_Selection = options_form.selectbox("Enter Item_Selection",options=[0,1],key='5')
                        Optional = options_form.selectbox("Enter Optional",options=['Y','N'],key='6')
                        Item_Name = options_form.text_input("Enter Item_Name as Text",value=a9)
                        Specification = options_form.text_input("Enter Specification as Text",value=a10)
                        Size_ = options_form.text_input("Enter Size_ as Text",value=a11)
                        Category = options_form.selectbox("Enter Category",options=['Equipment', 'Instrumentation', 'Valves & Filters','Piping & Ducting', 'Installation', 'Fabrication', 'Others','Piping & ducting', 'Fabrication item'],key='7')
                        Make = options_form.text_input("Enter Make as Text",value=a13)
                        Model = options_form.text_input("Enter Model as Text",value=a14)
                        Qty = options_form.text_input("Enter Qty as Number",value=a15)
                        TotalSetofQty = options_form.text_input("Enter TotalSetofQty as Number",value=a16)
                        TotalQty  = options_form.text_input("Enter TotalQty as Number",value=a17)
                        UnitRateSupply = options_form.text_input("Enter UnitRateSupply as Number",value=18)
                        Discount = options_form.text_input("Enter Discount as Number",value=a19)
                        UnitRateInst =  options_form.text_input("Enter UnitRateInst as Number",value=a20)
                        PurchaseFrom = options_form.text_input("Enter PurchaseFrom as Number",value=a21)
                        P_F_perc  = options_form.text_input("Enter P&F% as Number",value=a22)      
                        Freight_perc = options_form.text_input("Enter Freight_perc as Number",value=a23) 
                        DiscountedAmount = options_form.text_input("Enter DiscountedAmount as Number",value=a24)
                        Custom = options_form.text_input("Enter Custom as Number",value=a25)
                        Total_tax = options_form.text_input("Enter Total_tax as Number",value=a26)
                        Packing_F_w  = options_form.text_input("Enter Packing_F_w as Number",value=a27) 
                        Freight = options_form.text_input("Enter Freight as Number",value=a28)
                        TotalLogistics = options_form.text_input("Enter TotalLogistics Cost as Number",value=a29)
                        UnitLandedCost = options_form.text_input("Enter UnitLandedCost as Number",value=a30)
                        TotalCostPrice = options_form.text_input("Enter TotalCostPrice as Number",value=a31)
                        Remarks_Pre_sales = options_form.text_input("Enter Remarks_Pre_sales as Text",value=a32)
                        CommentsbySP = options_form.text_input("Enter CommentsbySP as Text",value=a33)
                        Comments_2021_07_25 = options_form.text_input("Enter Comments_2021_07_25 as Text",value=a34)
                        Flange_Qty = options_form.text_input("Enter Flange_Qty as Number",value=a35)
                        Totalflangeqty = options_form.text_input("Enter Totalflangeqty as Number",value=a36)
                        Unitcost = options_form.text_input("Enter Unitcost as Number",value=a37)
                        Total = options_form.text_input("Enter Total as Number",value=a38)
                        GasketQty = options_form.text_input("Enter GasketQty as Number",value=a39)
                        Unitcost_1 = options_form.text_input("Enter Unitcost_1 as Number",value=a40)
                        TotalCost = options_form.text_input("Enter TotalCost as Number",value=a41)
                        Nutboltqty = options_form.text_input("Enter Nutboltqty as Number",value=a42)
                        Totalqty = options_form.text_input("Enter Totalqty as Number",value=43)
                        Unitcost_2 = options_form.text_input("Enter Unitcost_2 as Number",value=a44)
                        Total_Cost_1 = options_form.text_input("Enter Total_Cost_1 as Number",value=a45)
                        Total_1 = options_form.text_input("Enter Total_1 as Number",value=a46)
                        Pipesurfacearea = options_form.text_input("Enter Pipesurfacearea as Number",value=a47)
                        Paintpricepersqmtr = options_form.text_input("Enter Paintpricepersqmtr as Number",value=a48)
                        Totalpaintprice = options_form.text_input("Enter Totalpaintprice as Number",value=a49)
                        ElbowQty = options_form.text_input("Enter ElbowQty as Number",value=a50)
                        UnitCost_ = options_form.text_input("Enter UnitCost_ as Number",value=a51)
                        TotalCost_ = options_form.text_input("Enter TotalCost_ as Number",value=a52)
                        Unitrateinstallation = options_form.text_input("Enter Unitrateinstallation as Number",value=a53)
                        Totalinstallationcost = options_form.text_input("Enter Totalinstallationcost as Number",value=a54)

                        button_press = options_form.form_submit_button(
                        label=f"{button_label}")
                    
                        if button_press == True:
                            try:
                                edit_data_comb(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                                Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                                Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost)
                               
                                st.success("Successfully Updated")
                                time.sleep(.2)
                                st.experimental_rerun()
                            except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                
                if funct == 'Delete Combined Table details':
                    df_C=combined_data()
                    df_C = df_C.sort_values('SN', ascending=True)
                    gd = GridOptionsBuilder.from_dataframe(df_C)
                    # gd.configure_pagination(enabled=True)
                    gd.configure_default_column(editable=True)
                    gd.configure_pagination(paginationAutoPageSize=True)
                    gd.configure_selection(selection_mode="single", use_checkbox=True)
                    gd.configure_grid_options(domLayout='normal')
                    gridoptions = gd.build()
                    grid_table=AgGrid(df_C,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                    allow_unsafe_jscode=True,theme='material')
                    sel_row = grid_table["selected_rows"]

                    X = st.selectbox(label="Do you want to delete?",options=['Select','YES', 'NO'])
                    btn = st.button("Delete")
                    selected_row = grid_table["selected_rows"]

                    
                    if selected_row and X=='YES':           
                            if btn:  
                                try:              
                                    delete_comb(str(selected_row[0]['SN']))
                                    st.success("Successfully Deleted")                        
                                    time.sleep(.2)
                                    st.experimental_rerun()
                                except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                    if X=='NO':
                            st.write("Deletion cancelled.")
                    else:
                        pass

                if funct == 'Insert Combined Table details':
                    df_C=combined_data()
                    df_C = df_C.sort_values('SN', ascending=True)
                    df_C = df_C.fillna(0)
                    gd = GridOptionsBuilder.from_dataframe(df_C)
                    # gd.configure_pagination(enabled=True)
                    gd.configure_default_column(editable=True) 
                    gd.configure_pagination(paginationAutoPageSize=True)
                    gd.configure_selection(selection_mode="single", use_checkbox=True)
                    gd.configure_grid_options(domLayout='normal')
                    gridoptions = gd.build()
                    grid_table=AgGrid(df_C,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                    allow_unsafe_jscode=True,theme='material')
                    st.info("Kindly fill all the columns as per type")
                    options_form = st.form("options_form")
                    SN=len(df_C)+1
                    TypeofFacility=options_form.selectbox("Enter Type of Facility",options=['G','T'],key='1') 
                    Area = options_form.text_input("Enter Area as Text") 
                    Testcell = options_form.selectbox("Enter the Test Cell as Number",options=[0,1,2,3,4],key='2') 
                    Package = options_form.selectbox("Enter Package",options=['Chilled Water (Minus)', 'Cooling Water', 'Compressed air','Compressed Air', 'HVAC', 'Purging System', 'Pit Drain','Engine Exhaust System', 'Treated Water', 'Acoustics', 'Grating','Sliding rail', 'False Ceiling', 'Glycol filling system','Chilled Water (Positive)', 'Gas Handling System'],key='3') 
                    Application = options_form.selectbox("Enter Application",options=['Chiller Station', 'Filling Station', 'Buffer Station','Supply Pump Station', 'Return Pump Station', 'Main Header','Main Header Ring', 'TC- 1', 'TC- 2', 'TC- 3', 'TC- 4','TC- 5', 'PCD-1&2', 'PCD-1&2 + SR-1&2', 'Cooling Station','Terrace', 'Compressed air connection', 'Up to Air Receiver Tank','Booster arrangement', 'From Tank to TF','Fuel Supply Pneumatic System & Spares', 'Chilled & Cooling Water Pneumatic System', 'Spares','Exhaust High Temperature Valve', 'Pneumatic Valves Supply','SR Equipment Connection', 'AR Equipment Connection','TC Equipment Connection', 'TC- 1 Equipment Connection','TC- 2 Equipment Connection', 'TC- 3 Equipment Connection','TC- 4 Equipment Connection', 'CR Connection', 'Technical floor ventilation', 'Soak Room Purging', 'Soak Room Ventilation', 'Fresh AHU', 'Recirculation AHU', 'Gas rooms scavenging', 'Test cells purging', 'CVS blower', 'After dilution', 'Main Line', 'Humidifier make \nup water', 'Chiller make-up water connections', 'Walls', 'Ceiling', 'Condensate drain', 'Before dilution', 'MR + ER', 'Chequer Plate', 'Grating', 'Humidifier + Chiller + CT make \nup water','Chamber Humidifier + Chiller + CT make \nup water', 'ACS','Spare', 'Air Washer connections', 'Vehicle movement','CR Ceiling', 'Glycol line', 'Glycol water solution','Glycol water solution line', 'Treated water line','Calibration gas supply','Fittings for Gas Panels, Purge, and Vent','Emergency shutdown system', 'By-pass arrangement','Gas Alarm System', 'Gas Management System', 'Installation'],key='4')
                    Item_Selection = options_form.selectbox("Enter Item_Selection",options=[0,1],key='5')
                    Optional = options_form.selectbox("Enter Optional",options=['Y','N'],key='6')
                    Item_Name = options_form.text_input("Enter Item_Name as Text")
                    Specification = options_form.text_input("Enter Specification as Text")
                    Size_ = options_form.text_input("Enter Size_as Text")
                    Category = options_form.selectbox("Enter Category",options=['Equipment', 'Instrumentation', 'Valves & Filters','Piping & Ducting', 'Installation', 'Fabrication', 'Others','Piping & ducting', 'Fabrication item'],key='7')
                    Make = options_form.text_input("Enter Make as Text")
                    Model = options_form.text_input("Enter Model as Text")
                    Uom = options_form.text_input("Enter UOM as Text")
                    Qty = options_form.text_input("Enter Qty as Number")
                    TotalSetofQty = options_form.text_input("Enter TotalSetofQty as Number")
                    TotalQty  = options_form.text_input("Enter TotalQty as Number")
                    UnitRateSupply = options_form.text_input("Enter UnitRateSupply as Number")
                    Discount = options_form.text_input("Enter Discount as Number")
                    UnitRateInst =  options_form.text_input("Enter UnitRateInst as Number")
                    PurchaseFrom = options_form.text_input("Enter PurchaseFrom as Number")
                    P_F_perc  = options_form.text_input("Enter P&F% as Number")      
                    Freight_perc = options_form.text_input("Enter Freight_perc as Number") 
                    DiscountedAmount = options_form.text_input("Enter DiscountedAmount as Number")
                    Custom = options_form.text_input("Enter Custom as Number")
                    Total_tax = options_form.text_input("Enter Total_tax as Number")
                    Packing_F_w  = options_form.text_input("Enter Packing_F_w as Number") 
                    Freight = options_form.text_input("Enter Freight as Number")
                    TotalLogistics = options_form.text_input("Enter TotalLogistics as Number")
                    UnitLandedCost = options_form.text_input("Enter UnitLandedCost as Number")
                    TotalCostPrice = options_form.text_input("Enter TotalCostPrice as Number")
                    Remarks_Pre_sales = options_form.text_input("Enter Remarks_Pre_sales as Text")
                    CommentsbySP = options_form.text_input("Enter CommentsbySP as Text")
                    Comments_2021_07_25 = options_form.text_input("Enter Comments_2021_07_25 as Text")
                    Flange_Qty = options_form.text_input("Enter Flange_Qty as Number")
                    Totalflangeqty = options_form.text_input("Enter Totalflangeqty as Number")
                    Unitcost = options_form.text_input("Enter Unitcost as Number")
                    Total = options_form.text_input("Enter Total as Number")
                    GasketQty = options_form.text_input("Enter GasketQty as Number")
                    Unitcost_1 = options_form.text_input("Enter Unitcost_1 as Number")
                    TotalCost = options_form.text_input("Enter TotalCost as Number")
                    Nutboltqty = options_form.text_input("Enter Nutboltqty as Number")
                    Totalqty = options_form.text_input("Enter Totalqty as Number")
                    Unitcost_2 = options_form.text_input("Enter Unitcost_2 as Number")
                    Total_Cost_1 = options_form.text_input("Enter Total_Cost_1 as Number")
                    Total_1 = options_form.text_input("Enter Total_1 as Number")
                    Pipesurfacearea = options_form.text_input("Enter Pipesurfacearea as Number")
                    Paintpricepersqmtr = options_form.text_input("Enter Paintpricepersqmtr as Number")
                    Totalpaintprice = options_form.text_input("Enter Totalpaintprice as Number")
                    ElbowQty = options_form.text_input("Enter ElbowQty as Number")
                    UnitCost_ = options_form.text_input("Enter UnitCost_ as Number")
                    TotalCost_ = options_form.text_input("Enter TotalCost_ as Number")
                    Unitrateinstallation = options_form.text_input("Enter Unitrateinstallation as Number")
                    Totalinstallationcost = options_form.text_input("Enter Totalinstallationcost as Number")

                    add_data = options_form.form_submit_button()
                    if add_data:
                            try:
                                
                                insert_com(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                                Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                                Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost)                   
                                st.success("successfully submitted")
                                time.sleep(.2)
                                st.experimental_rerun()
                            except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                    else :
                        pass



        if nav=="Electrical BOM":
            funct1 = st.selectbox(label="Select the changes", options = ['View Electrical BOM Details','Update Electrical BOM Details','Delete Electrical BOM Details','Insert Electrical BOM Details'])
            
            if funct1 == 'View Electrical BOM Details':
                df_E=electrical_data()
                df_E = df_E.sort_values('SN', ascending=True)
                gd = GridOptionsBuilder.from_dataframe(df_E)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                
            if funct1 == 'Update Electrical BOM Details':
                df_E=electrical_data()
                df_E = df_E.sort_values('SN', ascending=True)
                df_E = df_E.fillna(0)
                gd = GridOptionsBuilder.from_dataframe(df_E)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                sel_row = grid_table["selected_rows"]

                if sel_row:
                    dfn1=pd.DataFrame(sel_row)
                    b1=dfn1["SN"][0]
                    b2=dfn1["Package"][0]
                    b3=dfn1["Category"][0]
                    b4=dfn1["Area"][0]
                    b5=dfn1["PanelName"][0]
                    b6=dfn1["ItemHead"][0]
                    b7=dfn1["ItemName"][0]
                    b8=dfn1["ItemSelection"][0]
                    b9=dfn1["NoofPanels"][0]
                    b10=dfn1["NoofMCCBACB"][0]
                    b11=dfn1["NoofMPCB"][0]
                    b12=dfn1["NoofVFDSoft starteretc"][0] 
                    b13=dfn1["TotalNoofcableruns"][0]
                    b14=dfn1["FEEDERType"][0]
                    b15=dfn1["ITEMDESCRIPTIONS"][0]
                    b16=dfn1["Load(kW)"][0] 
                    b17=dfn1["FullLoadCurrent"][0]
                    b18=dfn1["MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY"][0]
                    b19=dfn1["MAKE"][0] 
                    b20=dfn1["ModelNo"][0]
                    b21=dfn1["APPLICATION"][0]
                    b22=dfn1["UOM"][0]
                    b23=dfn1["QTY"][0]
                    b24=dfn1["TOTALQTY"][0]
                    b25=dfn1["UnitRateSupply"][0]
                    b26=dfn1["Discount"][0]
                    b27=dfn1["PurchaseFrom"][0]
                    b28=dfn1["P&F%"][0]
                    b29=dfn1["Freight%"][0]
                    b30=dfn1["DiscountedAmount"][0]
                    b31=dfn1["Custom"][0]
                    b32=dfn1["TotalLogistics"][0]
                    b33=dfn1["UnitLandedCost"][0]
                    b34=dfn1["TotalCostPrice"][0]
                    b35=dfn1["UnitSalesPrice"][0]
                    b36=dfn1["TotalSalesPrice"][0]
                    b37=dfn1["UnitUpliftCostVsSales"][0]
                    b38=dfn1["Remark"][0]              
                    st.info("Kindly check and update all the columns as per the type")       
                    button_label = "Edit the data"
                    options_form = st.form(key='form2', clear_on_submit=True)

                    SN=b1
                    Package=options_form.selectbox("Enter Type of Package",options=['Electrical & System Integ', 'Security System', 'Safety System'],key='1')
                    Category=Category = options_form.selectbox("Enter the Category",options=['Electrical', 'Lighting & Sockets', 'PLC', 'CCTV','Fire Detection', 'Gas Detection', 'Water mist','Sprinkler System', 'CO2 based suppression system', 'PA System','CCTV System', 'Wirless Lan N/W', 'UPS', 'Earthing', 'AHF'],key='2') 
                    Area = options_form.selectbox("Select the Area",options=['Citical','Common','Control room','Gas Room','General Utility','Ground Floor','MDB','Soak Room','Soak Room-1','Soak Room-2','TC-1','TC-2','TC-3','TC-4','TC,SR,TR and TF','Technical Floor','UPS','VTC','VTC-1','VTC-2','VTC-3','VTC-4','Blank'],key='3') 
                    PanelName = options_form.selectbox("Enter Package",options=['C.R DB','CCTV System','CO2 bases suppression system','Common','DB','EDB-1','EDB-2','Fire Detection','Gas Detection','Gas Room DB','General Utility Panel','LDB-1','Main Cabinet','MDB','MDB-2','PA System','Remote Box','Safety Panel','Sprinkler System','SR-1 LDB','SR-2 LDB','TC-1 LDB','TC-2 LDB','Technical Floor DB','Test Cell','UPS Panel','VTC-1 PCC','VTC-2 PCC','VTC-3 PCC','VTC-4 PCC','Water Mist','Wireless LAN N/W'],key='4') 
                    ItemHead = options_form.selectbox("Enter Application",options=['Panel', 'Cables', 'Inst. material', 'Inst. & Commissioning','Light', 'Stands', 'Sockets', 'lighting & Sockets', 'Hardware','Inst. Material', 'Cameras', 'Recorder', 'Software', 'Workstation','Monitor', 'Headphone', 'Microphone', 'Hard Disc', 'Switch','Stand', 'Rack', 'Cord', 'Face plate', 'Server', 'UPS', 'Erection','Detectors', 'Bracket', 'Card', 'Panel & Skid', 'Flexible tube','Supervision', 'Pump', 'Tank', 'Material', 'PA System','Inst. & commissioning', 'CCTV', 'Wirless Lan N/W'],key='5')
                    ItemName = options_form.selectbox("Enter Item_Selection",options=["Switchgears", 'Control Accessories', 'Enclosure', 'Power Cable','Cable Tray', 'Other Installation Material','Inst. & Commissioning', 'TC Lighting', 'Emergency Lighting','Other area Lighting', 'Terrace Lighting', 'Stands', 'TC Sockets','Other area Sockets', 'Lighting Structure', 'Glands', 'Conduits','HMI & SCADA', 'Programming & Development Software', 'Cables','Inst. Material', 'Relay', 'Power Adopter ','PTZ Dome Network Camera', 'HDTV Network Camera', 'Cameras',
            'Bullet Cameras', 'NVR ( Network Video Recorder)',
            'Viewing and Management software', 'PC workstation ', 'Monitor',
            'Headphone', 'Moicrophone', 'HDD 6 TB', 'POE Switch', 'Stand','19U Rack', '6U Rack', 'Patch Panel', 'Patch Cord', 'Face Plate', 'HDMI Cable', 'CAT 6 Cable', 'Gland', 'Conduit', 'Brackets', 'Server', 'UPS', 'ERection', ' Flame detectors', 'Flame detectors', 'Heat detector', 'Smoke Detector', 'Smoke cum Heat (Multi Criteria) Detector',
            'Ductable Smoke Detector', 'Vesda System', 'LHS Cable','Hooter Cum strobe ', 'Hooter ', 'Hooter', 'Monitor module','Control module', 'Relay module', 'Zone module', 'Release module','Isolator Module ', 'Module ', 'Manual call point ',
            'Manual abort switch', 'Manual abort cum release switch', 'Exit signage Board', 'Response Indicator',
            'Electrical Panel For Monitor & Control Modules',
            'Cable ( Fire Alarm Panel to sensor and modules)',
            'Cable (UPS DB to Fire Alarm Panel)', 'Cable ', 'Fire alarm panel',
            'Optic Network Card', 'Backnet Card', 'Battery Charger', 'Battery',
            'Discharge Display', 'Repeater Panel', 'Erection', 'HC sensor',
            'O2 Sensor', 'CNG Sensor', 'LPG Sensor', 'CO sensor', 'CO2 Sensor',
            'H2 Sensor', 'Nox (NO) Sensor', 'Nox (NO2) Sensor','Propane / Air   (C3H8/THC)', 'Butane (C4H10)','Gas Detection Centralized Cabinet ', 'Gas Detection remote Cabinet', 'Gas Detection Test cell Cabinet',  'Cable (UPS DB to Gas Alarm Panel)',
            'Cable (Gas Alarm Panel to Gas sensors)', 'Communication Cable', 'Calibration', 'Panel & Skid', 'Flexible tube', 'Supervision', 'Pump', 'Tank', 'Material'],key='6')
                    ItemSelection  = options_form.selectbox("Enter ItemSelection",options=[1,0],key='7')
                    NoofPanels = options_form.text_input("Enter No of Panels as Number",value=b9)
                    NoofMCCBACB = options_form.text_input("Enter No of MCCBACB as Number",value=b10)
                    NoofMPCB = options_form.text_input("Enter No of MPCB as Number",value=b11)
                    NoofVFDSoftstarteretc = options_form.text_input("Enter No of VFD Soft starteretc as Number",value=b12)
                    TotalNoofcableruns = options_form.text_input("Enter Total No of cable runs as Text",value=b13)
                    FEEDERType = options_form.text_input("Enter FEEDER Type as Text",value=b14)
                    ITEMDESCRIPTIONS = options_form.text_input("Enter Item Descriptions as Text",value=b15)
                    LoadKW = options_form.text_input("Enter the Load as Number",value=b16)
                    FullLoadCurrent = options_form.text_input("Enter the Full Load Current as Number",value=b17)
                    MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY  = options_form.text_input("Enter Min Breaker Sizing cable current capacity as Number",value=b18)
                    make = options_form.text_input("Enter the Make as Text",value=b19)
                    ModelNo= options_form.text_input("Enter model no as Text",value=b20)
                    Application = options_form.text_input("Enter Application as Text",value=b21)
                    Uom =  options_form.text_input("Enter the Uom as Text",value=b22)
                    Qty = options_form.text_input("Enter the Qty as Number",value=b23)
                    TotalQty = options_form.text_input("Enter Total Qty as Number",value=b24)
                    UnitRateSupply  = options_form.text_input("Enter Unit Rate Supply as Number",value=b25)      
                    Discount = options_form.text_input("Enter Discount as Number",value=b26)
                    PurchaseFrom = options_form.text_input("Enter Purchase from as Number",value=b27)
                    PF = options_form.text_input("Enter the Purchase freight percentage as Number",value=b28)
                    Freight = options_form.text_input("Enter Freight percentage as Number",value=b29)
                    DiscountedAmount = options_form.text_input("Enter the Discounted Amount as Number",value=b30)
                    Custom = options_form.text_input("Enter Custom as Number",value=b31)
                    TotalLogistics = options_form.text_input("Enter Total Logistics Cost as Number",value=b32)
                    UnitLandedCost = options_form.text_input("Enter the Unit landed Cost as Number",value=b33)
                    TotalCostPrice= options_form.text_input("Enter Total Cost Price as Number",value=b34)
                    Unitsalesprice = options_form.text_input("Enter the unit sales price as Number",value=b35)
                    Totalsalesprice = options_form.text_input("Enter Total sales price as Number",value=b36)
                    UnitUpliftCostVsSales = options_form.text_input("Enter Unit uplift cost vs sales as Number",value=b37)
                    Remark = options_form.text_input("Enter Remark as Text",value=b38)

                    button_press = options_form.form_submit_button(
                    label=f"{button_label}")
                    
                    if button_press == True:
                        try:
                            edit_elec_bom(SN,Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                        FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                        TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark)
                            st.success("Successfully Updated")
                            time.sleep(.2)
                            st.experimental_rerun()
                        except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
            
            if funct1 == 'Delete Electrical BOM Details':
                df_E=electrical_data()
                df_E=df_E.sort_values("SN",ascending=True)
                gd = GridOptionsBuilder.from_dataframe(df_E)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                sel_row = grid_table["selected_rows"]
                X = st.selectbox(label="Do you want to delete?",options=['Select','YES', 'NO'])
                btn = st.button("Delete")

                selected_row = grid_table["selected_rows"]          
                if selected_row and X=='YES':          
                        if btn:  
                            try:             
                                delete_elec_bom(str(selected_row[0]['SN']))
                                st.success("Successfully Deleted")
                                time.sleep(.2)
                                st.experimental_rerun()
                            except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                if X=='NO':
                        st.write("Deletion cancelled.")
                else:
                    pass

            if funct1 == "Insert Electrical BOM Details":
                df_E=electrical_data()
                df_E=df_E.sort_values("SN",ascending=True)
                df_E = df_E.fillna(0)
                gd = GridOptionsBuilder.from_dataframe(df_E)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                st.info("Kindly fill all the columns as per column type")
                options_form = st.form("options_form")
                SN = SN=len(df_E)+1
                Package=options_form.selectbox("Enter Type of Package",options=['Electrical & System Integ', 'Security System', 'Safety System'],key='1') 
                Category = options_form.selectbox("Enter the Category",options=['Electrical', 'Lighting & Sockets', 'PLC', 'CCTV','Fire Detection', 'Gas Detection', 'Water mist','Sprinkler System', 'CO2 based suppression system', 'PA System','CCTV System', 'Wirless Lan N/W', 'UPS', 'Earthing', 'AHF'],key='sss') 
                Area = options_form.selectbox("Enter the Test Area",options=['MDB', 'VTC -1', 'Soak Room', 'VTC -2', 'Soak Room-2','VTC -3', 'VTC -4', 'Control room', 'Technical Floor', 'Gas Room','General Utility', 'UPS ', 'Citical', 'TC, SR, CR and TF', 'TC -1','TC -2', 'TC -3', 'TC -4', 'Soak Room-1', 'Common', 'VTC','Ground Floor'],key='2') 
                PanelName = options_form.selectbox("Enter Package",options=['MDB', 'MDB - 2', 'MDB -2', 'VTC -1 PCC', 'TC-1 LDB', 'EDB -1','SR-1 LDB', 'VTC -2 PCC', 'TC-2 LDB', 'EDB -2', 'SR-2 LDB', 'VTC -3 PCC', 'LDB -1', 'EDB', 'VTC -4 PCC', 'C.R DB','Technical Floor DB', 'Gas Room DB', 'General Utility Panel','UPS Panel', 'Safety Panel', 'DB', 'Main Cabinet','Remote Box', 'Test Cell', 'Common', 'Fire Detection','Gas Detection', 'Water Mist', 'Sprinkler System','CO2 based suppression system', 'PA System', 'CCTV System','Wirless Lan N/W'],key='3') 
                ItemHead = options_form.selectbox("Enter Application",options=['Panel', 'Cables', 'Inst. material', 'Inst. & Commissioning','Light', 'Stands', 'Sockets', 'lighting & Sockets', 'Hardware','Inst. Material', 'Cameras', 'Recorder', 'Software', 'Workstation','Monitor', 'Headphone', 'Microphone', 'Hard Disc', 'Switch','Stand', 'Rack', 'Cord', 'Face plate', 'Server', 'UPS', 'Erection','Detectors', 'Bracket', 'Card', 'Panel & Skid', 'Flexible tube','Supervision', 'Pump', 'Tank', 'Material', 'PA System','Inst. & commissioning', 'CCTV', 'Wirless Lan N/W'],key='4')
                ItemName = options_form.selectbox("Enter Item_Selection",options=["Switchgears", 'Control Accessories', 'Enclosure', 'Power Cable','Cable Tray', 'Other Installation Material','Inst. & Commissioning', 'TC Lighting', 'Emergency Lighting','Other area Lighting', 'Terrace Lighting', 'Stands', 'TC Sockets','Other area Sockets', 'Lighting Structure', 'Glands', 'Conduits','HMI & SCADA', 'Programming & Development Software', 'Cables','Inst. Material', 'Relay', 'Power Adopter ','PTZ Dome Network Camera', 'HDTV Network Camera', 'Cameras',
        'Bullet Cameras', 'NVR ( Network Video Recorder)',
        'Viewing and Management software', 'PC workstation ', 'Monitor',
        'Headphone', 'Moicrophone', 'HDD 6 TB', 'POE Switch', 'Stand','19U Rack', '6U Rack', 'Patch Panel', 'Patch Cord', 'Face Plate', 'HDMI Cable', 'CAT 6 Cable', 'Gland', 'Conduit', 'Brackets', 'Server', 'UPS', 'ERection', ' Flame detectors', 'Flame detectors', 'Heat detector', 'Smoke Detector', 'Smoke cum Heat (Multi Criteria) Detector',
        'Ductable Smoke Detector', 'Vesda System', 'LHS Cable','Hooter Cum strobe ', 'Hooter ', 'Hooter', 'Monitor module','Control module', 'Relay module', 'Zone module', 'Release module','Isolator Module ', 'Module ', 'Manual call point ',
        'Manual abort switch', 'Manual abort cum release switch', 'Exit signage Board', 'Response Indicator',
        'Electrical Panel For Monitor & Control Modules',
        'Cable ( Fire Alarm Panel to sensor and modules)',
        'Cable (UPS DB to Fire Alarm Panel)', 'Cable ', 'Fire alarm panel',
        'Optic Network Card', 'Backnet Card', 'Battery Charger', 'Battery',
        'Discharge Display', 'Repeater Panel', 'Erection', 'HC sensor',
        'O2 Sensor', 'CNG Sensor', 'LPG Sensor', 'CO sensor', 'CO2 Sensor',
        'H2 Sensor', 'Nox (NO) Sensor', 'Nox (NO2) Sensor','Propane / Air   (C3H8/THC)', 'Butane (C4H10)','Gas Detection Centralized Cabinet ', 'Gas Detection remote Cabinet', 'Gas Detection Test cell Cabinet',  'Cable (UPS DB to Gas Alarm Panel)',
        'Cable (Gas Alarm Panel to Gas sensors)', 'Communication Cable', 'Calibration', 'Panel & Skid', 'Flexible tube', 'Supervision', 'Pump', 'Tank', 'Material'],key='5')
                ItemSelection  = options_form.selectbox("Enter ItemSelection",options=[1,0],key='6')
                NoofPanels = options_form.text_input("Enter No of Panels as Number")
                NoofMCCBACB = options_form.text_input("Enter No of MCCBACB as Number")
                NoofMPCB = options_form.text_input("Enter No of MPCB as Number")
                NoofVFDSoftstarteretc = options_form.text_input("Enter No of VFD Soft starteretc as Number")
                TotalNoofcableruns = options_form.text_input("Enter Total No of cable runs as Text")
                FEEDERType = options_form.text_input("Enter FEEDER Type as Text")
                ITEMDESCRIPTIONS = options_form.text_input("Enter Item Descriptions as Text")
                LoadKW = options_form.text_input("Enter the Load as Number")
                FullLoadCurrent = options_form.text_input("Enter the Full Load Current as Number")
                MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY  = options_form.text_input("Enter Min Breaker Sizing cable current capacity as Number")
                make = options_form.text_input("Enter the Make as Text")
                ModelNo= options_form.text_input("Enter model no as Text")
                Application = options_form.text_input("Enter Application as Text")
                Uom =  options_form.text_input("Enter the Uom as Text")
                Qty = options_form.text_input("Enter the Qty as Number")
                TotalQty = options_form.text_input("Enter Total Qty as Number")
                UnitRateSupply  = options_form.text_input("Enter Unit Rate Supply as Number")      
                Discount = options_form.text_input("Enter Discount as Number")
                PurchaseFrom = options_form.text_input("Enter Purchase from as Number")
                PF = options_form.text_input("Enter the Purchase freight percentage as Number")
                Freight = options_form.text_input("Enter Freight percentage as Number")
                DiscountedAmount = options_form.text_input("Enter the Discounted Amount as Number")
                Custom = options_form.text_input("Enter Custom as Number")
                TotalLogistics = options_form.text_input("Enter Total Logistics as Number")
                UnitLandedCost = options_form.text_input("Enter the Unit landed Cost as Number")
                TotalCostPrice= options_form.text_input("Enter Total Cost Price as Number")
                Unitsalesprice = options_form.text_input("Enter the unit sales price as Number")
                Totalsalesprice = options_form.text_input("Enter Total sales price as Number")
                UnitUpliftCostVsSales = options_form.text_input("Enter Unit uplift cost vs sales as Number")
                Remark = options_form.text_input("Enter Remark as Text")
            

                add_data = options_form.form_submit_button()
                if add_data:
                        try:
                            add_elec_add(SN,Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                        FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                        TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark)
                            st.success("successfully submitted")                   
                            time.sleep(.2)
                            st.experimental_rerun()
                        except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                else :
                    pass
        
        if nav=="Summary services":
            funct2 = st.selectbox(label="Select the changes", options = ['View Summary Services Details','Update Summary Services Details','Delete Summary Services Details','Insert Summary Services Details'])
            if funct2=='View Summary Services Details':
                df_S=summary_services_data()
                df_S=df_S.sort_values("SN",ascending=True)
                total=df_S['NVC'].sum()
                gd = GridOptionsBuilder.from_dataframe(df_S)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_S,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                st.write("Total NVC Cost =",str(total))
                
            if funct2=='Update Summary Services Details':
                df_S=summary_services_data()
                df_S=df_S.sort_values("SN",ascending=True)
                gd = GridOptionsBuilder.from_dataframe(df_S)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_S,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                sel_row2=grid_table['selected_rows']
                if sel_row2:
                    dfn2=pd.DataFrame(sel_row2)
                    c1=dfn2['SN'][0]
                    c2=dfn2['Service_item'][0]
                    c3=dfn2['Selection'][0]
                    c4=dfn2['NVC'][0]
                    c5=dfn2['Remarks'][0]
                    st.info("Kindly check and update all the columns as per type")                   
                    button_label = "Edit the data"
                    options_form = st.form(key='form2', clear_on_submit=True)

                    sn=c1
                    service_item=options_form.text_input("Enter Service item as Text",value=c2)
                    selection_summ=options_form.text_input("Enter the selection as Text",value=c3)
                    nvc=options_form.text_input("Enter the NVC value as Number",value=c4)
                    remark_summ=options_form.text_input("Enter the remarks as Text",value=c5)
                    button_press = options_form.form_submit_button(
                    label=f"{button_label}")
                                
                    if button_press:
                        try:
                            update_summary(sn, service_item, selection_summ, nvc, remark_summ)
                            st.success("successfully submitted")
                            time.sleep(.2)
                            st.experimental_rerun()
                        except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                    else:
                        pass

            if funct2=='Delete Summary Services Details':
                df_S=summary_services_data()
                df_S=df_S.sort_values("SN",ascending=True)
                ##total_value=df_S['nvc'].sum()
                gd = GridOptionsBuilder.from_dataframe(df_S)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_S,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                selected_row3 = grid_table["selected_rows"]
                X = st.selectbox(label="Do you want to delete?",options=['Select','YES', 'NO'])
                btn = st.button("Delete")
                selected_row3 = grid_table["selected_rows"]
            
                if selected_row3 and X=='YES':           
                        if btn:        
                            try:        
                                delete_summary(str(selected_row3[0]['SN']))
                                st.success("Successfully Deleted")                        
                                time.sleep(.2)
                                st.experimental_rerun()
                            except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                if X=='NO':
                        st.write("Deletion cancelled.")
                else:
                    pass

            if funct2=='Insert Summary Services Details':
                df_S=summary_services_data()
                df_S=df_S.sort_values("SN",ascending=True)
                ##total_value=df_S['nvc'].sum()
                gd = GridOptionsBuilder.from_dataframe(df_S)
                gd.configure_default_column(editable=True)
                gd.configure_pagination(paginationAutoPageSize=True)
                gd.configure_selection(selection_mode="single", use_checkbox=True)
                gd.configure_grid_options(domLayout='normal')
                gridoptions = gd.build()
                grid_table=AgGrid(df_S,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                                allow_unsafe_jscode=True,theme='material')
                st.info("Kindly add the columns as per type")
                options_form=st.form("options_form")
                sn=len(df_S)+1
                service_item=options_form.selectbox("Enter the service item",options=['1 X Project Manager, 1 X Project engineer for site operation and 1X Safety officer','Engineering','Installation Supervision','Commissioning','Safety Security site administration','Material Handling','Travel/Conveyance/Lodging and boarding','Support- AVL-AT','Material Transportation',
                                                                                    'Construction power and other utilities','Expenses before handover','Civil works'])
                selection_summ=options_form.text_input("Enter the selection as Text")
                nvc=options_form.text_input("Enter the NVC value as Number")
                remark_summ=options_form.text_input("Enter the remarks as Text")
                
                add_data1=options_form.form_submit_button()
                if add_data1:
                    try:
                        insert_summary(sn,service_item,selection_summ,nvc,remark_summ)
                        st.success("successfully submitted")
                        time.sleep(.2)
                        st.experimental_rerun()
                    except (Exception, psycopg2.DatabaseError) as error:                      
                                    error_message = "Warning: {}".format(str(error))
                                    st.warning(error_message)
                else:
                    pass
                
        if nav=="Overall Summary":

            ##st.markdown("<h1 style='text-align: center; color: blue;'>Update page</h1>", unsafe_allow_html=True)
            label_text = "SELECT AN OPTION TO VIEW SUMMARY OR TO ADD INPUTS TO SUMMARY PAGE"

            # Format the label using Markdown
            label_formatted = f"<span style='font-size:20px; color:blue'>{label_text}</span>"

            # Display the formatted label using st.markdown
            st.markdown(label_formatted, unsafe_allow_html=True)

            nav11= option_menu(menu_title='', options=['SUMMARY','UPDATE'], orientation="horizontal")
            

            if nav11=='UPDATE':
                nav1=st.radio(label='Select the table in which datas to be updated',options=['Test Bed Utilities','Services'])
                
                if nav1=='Test Bed Utilities': 
                    with st.form("My Form"):
                        Analyzergasextraction=st.text_input("Enter the Analyzer gas extraction cost") 
                        Analyzergasextraction = int(Analyzergasextraction) if Analyzergasextraction else 0
                        Sealing=st.text_input("Enter the Sealing cost")
                        Sealing = int(Sealing) if Sealing else 0
                        misc=st.text_input("Enter the Misc. cost")
                        misc = int(misc) if misc else 0
                        bms=st.text_input("Enter the Building Management System cost")
                        bms = int(bms) if bms else 0
                        cfs_remark=st.text_input("Enter the Cooling fluid system remarks")
                        twds_remark=st.text_input("Enter the Treated water distribution system remarks")
                        cads_remark=st.text_input("Enter the Compressed air distribution system remarks")
                        hvac_remark=st.text_input("Enter the HVAC system remarks")
                        ps_remark=st.text_input("Enter the Purging system remarks")
                        ghs_remark=st.text_input("Enter the Gas handling system remarks")
                        cpds_remark=st.text_input("Enter the Condensate+pit drinage system remarks")
                        ss_age=st.text_input("Enter the Scavenging system (Analyzer gas extraction) remarks")
                        ees_remark=st.text_input("Enter the Exhaust extraction system remarks")
                        tc_remark=st.text_input("Enter the Thermal control(Doors, Windows, Lining, shutter, etc.) remarks")
                        srs_remark=st.text_input("Enter the Sliding rail system remarks")
                        seal_remark=st.text_input("Enter the Sealing system remarks")
                        misc_remark=st.text_input("Enter the Misc. remarks")
                        bms_remark=st.text_input("Enter the Bilding management system remarks")
                        
                        
                        submitted = st.form_submit_button("submit")

                        if submitted:
                            st.session_state['Analyzergasextraction']=int(Analyzergasextraction)
                            st.session_state['Sealing']=int(Sealing)
                            st.session_state['misc']=int(misc)
                            st.session_state['bms']=int(bms)
                            st.session_state['cfs_remark']=cfs_remark
                            st.session_state['twds_remark']=twds_remark
                            st.session_state['cads_remark']=cads_remark
                            st.session_state['hvac_remark']=hvac_remark
                            st.session_state['ps_remark']=ps_remark
                            st.session_state['ghs_remark']=ghs_remark
                            st.session_state['cpds_remark']=cpds_remark
                            st.session_state['ss_age']=ss_age
                            st.session_state['ees_remark']=ees_remark
                            st.session_state['tc_remark']=tc_remark
                            st.session_state['srs_remark']=srs_remark
                            st.session_state['seal_remark']=seal_remark
                            st.session_state['misc_remark']=misc_remark
                            st.session_state['bms_remark']=bms_remark
                            
                            st.success("Values and comments added successfully")
                            time.sleep(.2)
                            st.experimental_rerun()
                
                if nav1=='Services':
                    with st.form("My Form"):
                        ext_war=st.text_input("Enter 1 year Extended warranty cost")
                        ext_war = int(ext_war) if ext_war else 0
                        mat_han=st.text_input("Enter the Material Handling at Site cost")
                        mat_han = int(mat_han) if mat_han else 0
                        ins_comm=st.text_input("Enter the Installation & Commissioning Utilities cost")
                        ins_comm = int(ins_comm) if ins_comm else 0
                        ins=st.text_input("Enter the Transit insurance and Site insurance cost")
                        ins = int(ins) if ins else 0
                        site_proj=st.text_input("Enter the Site Project Office cost") 
                        site_proj = int(site_proj) if site_proj else 0
                        engg_services_remark=st.text_input("Enter the Engineering, Installation Supervision, Commissioning, Project management  remarks")
                        prev_main_remark=st.text_input("Enter the Preventive maintenance during warranty remarks")
                        ext_war_remark=st.text_input("Enter the 1 year extended warranty remarks")
                        mat_han_remark=st.text_input("Enter the Material Handling at Site  remarks")
                        ins_comm_remark=st.text_input("Enter the Installation & Commissioning Utilities remarks")
                        ins_remark=st.text_input("Enter the Transit insurance and Site insurance remarks")
                        site_proj_remark=st.text_input("Enter the Site Project Office remarks")
                        submitted = st.form_submit_button("submit")
                        
                        if submitted:
                            st.session_state['ext_war']=int(ext_war)
                            st.session_state['mat_han']=int(mat_han)
                            st.session_state['ins_comm']=int(ins_comm)
                            st.session_state['ins']=int(ins)
                            st.session_state['site_proj']=int(site_proj)
                            st.session_state['engg_services_remark']=engg_services_remark
                            st.session_state['prev_main_remark']=prev_main_remark
                            st.session_state['ext_war_remark']=ext_war_remark
                            st.session_state['mat_han_remark']=mat_han_remark
                            st.session_state['ins_comm_remark']=ins_comm_remark
                            st.session_state['ins_remark']=ins_remark
                            st.session_state['site_proj_remark']=site_proj_remark
                            st.success("Values and comments added successfully")
                            time.sleep(.2)
                            st.experimental_rerun()
                            





            if nav11=='SUMMARY':
                
                st.markdown("<h1 style='text-align: center; color: blue;'>SUMMARY</h1>", unsafe_allow_html=True)
                col1,col2=st.columns(2)
                with col1:
                        st.write("Project:    ",Project)
                with col2:
                        st.write("Offer no:    ",str(Offer_no))

                col3,col4=st.columns(2)
                with col3:
                        st.write("Customer:    ",Customer)
                with col4:
                        st.write("Date of Offer:    ",str(Date_of_offer))

                col5,col6=st.columns(2)
                with col5:
                        st.write("No. of Test Beds:    ",No_of_Testbeds)
                with col6:
                        st.write("Revision:    ",str(Revision))

                st.header("Testbed Utilities")

                conn = psycopg2.connect(database="BOM_Automation", user="postgres", password="admin", host="localhost", port="5432")
                cur = conn.cursor()
                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Chilled Water (Minus)' GROUP BY package;")
                chilledwater = cur.fetchone()
                package,totalprice=chilledwater
                totalprice=int(totalprice)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Treated Water' GROUP BY package;")
                treatedwater = cur.fetchone()
                package,totalprice1=treatedwater
                totalprice1=int(totalprice1)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Compressed air' GROUP BY package;")
                compressedair = cur.fetchone()
                package,totalprice2=compressedair
                totalprice2=int(totalprice2)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'HVAC' GROUP BY package;")
                hvac = cur.fetchone()
                package,totalprice3=hvac
                totalprice3=int(totalprice3)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Purging System' GROUP BY package;")
                purgingsystem = cur.fetchone()
                package,totalprice4=purgingsystem
                totalprice4=int(totalprice4)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Gas Handling System' GROUP BY package;")
                gashandlingsystem = cur.fetchone()
                package,totalprice5=gashandlingsystem
                totalprice5=int(totalprice5)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Pit Drain' GROUP BY package;")
                pitdrain = cur.fetchone()
                package,totalprice6=pitdrain
                totalprice6=int(totalprice6)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Engine Exhaust System' GROUP BY package;")
                engineexhaustsystem = cur.fetchone()
                package,totalprice7=engineexhaustsystem
                totalprice7=int(totalprice7)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Acoustics' GROUP BY package;")
                acoustics = cur.fetchone()
                package,totalprice8=acoustics
                totalprice8=int(totalprice8)

                cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Sliding rail' GROUP BY package;")
                slidingrail = cur.fetchone()
                package,totalprice9=slidingrail
                totalprice9=int(totalprice9)

                cur.execute("select sum(nvc) from summary_services;")
                engg_services = cur.fetchone()
                sum=engg_services[0]
                engg_services=int(sum)
                         
                cur.close()

                Analyzergasextraction=st.session_state['Analyzergasextraction']
                Sealing=st.session_state['Sealing']
                misc=st.session_state['misc']
                bms=st.session_state['bms']   
                cfs_remark=st.session_state['cfs_remark']
                twds_remark=st.session_state['twds_remark']
                cads_remark=st.session_state['cads_remark']
                hvac_remark=st.session_state['hvac_remark']
                ps_remark=st.session_state['ps_remark']
                ghs_remark=st.session_state['ghs_remark']
                cpds_remark=st.session_state['cpds_remark']
                ss_age=st.session_state['ss_age']
                ees_remark=st.session_state['ees_remark']
                tc_remark=st.session_state['tc_remark']
                srs_remark=st.session_state['srs_remark']
                seal_remark=st.session_state['seal_remark']
                misc_remark=st.session_state['misc_remark']
                bms_remark=st.session_state['bms_remark']

                ##df2
                ext_war=st.session_state['ext_war']
                mat_han=st.session_state['mat_han']
                ins_comm=st.session_state['ins_comm']
                ins=st.session_state['ins']
                site_proj=st.session_state['site_proj']

                engg_services_remark=st.session_state['engg_services_remark']
                prev_main_remark=st.session_state['prev_main_remark']
                ext_war_remark=st.session_state['ext_war_remark']
                mat_han_remark=st.session_state['mat_han_remark']
                ins_comm_remark=st.session_state['ins_comm_remark']
                ins_remark=st.session_state['ins_remark']
                site_proj_remark=st.session_state['site_proj_remark']


                ##df1
                data={
                    'SLNO':[1,2,3,4,5,6,7,8,9,10,11,12,13,14],
                    'Facility Name':['Cooling fluid system','Treated water distribution system','Compressed air distribution system ','HVAC system','Purging system',
                                    'Gas handling system','Condensate + Pit drainage system','Scavenging system (Analyzer gas extraction)',
                                    'Exhaust Extraction SYstem','Thermal control (Doors, Windows, Lining, shutter, etc.)','Sliding rail system',
                                    'Sealing','Misc.','Building Management System'],
                    'UOM':['NOS']*14,
                    'QTY':[1]*14,
                    'Optimized Cost':[totalprice,totalprice1,totalprice2,totalprice3,totalprice4,totalprice5,totalprice6,Analyzergasextraction,
                                    totalprice7,totalprice8,totalprice9,Sealing,misc,bms]
                    }

                df = pd.DataFrame(data)

                sum=df['Optimized Cost'].sum()           
                ##used to find value for Preventive maintenance during warranty in df2
                prev_main=(sum*3)/100
                
                cont1=(totalprice/sum)*100
                cont2=(totalprice1/sum)*100
                cont3=(totalprice2/sum)*100
                cont4=(totalprice3/sum)*100
                cont5=(totalprice4/sum)*100
                cont6=(totalprice5/sum)*100
                cont7=(totalprice6/sum)*100
                cont8=(df.loc[7, 'Optimized Cost']/sum)*100
                cont9=(totalprice7/sum)*100
                cont10=(totalprice8/sum)*100
                cont11=(totalprice9/sum)*100
                cont12=(df.loc[11, 'Optimized Cost']/sum)*100
                cont13=(df.loc[12, 'Optimized Cost']/sum)*100
                cont14=(df.loc[13, 'Optimized Cost']/sum)*100            

                tup_optimisedcost=[cont1,cont2,cont3,cont4,cont5,cont6,cont7,cont8,cont9,cont10,cont11,cont12,cont13,cont14]
                df['%_contributor']=tup_optimisedcost
                df['Optimization Remarks']=[cfs_remark,twds_remark,cads_remark,hvac_remark,ps_remark,
                                            ghs_remark,cpds_remark,
                                            ss_age,ees_remark,tc_remark,srs_remark,seal_remark,misc_remark,bms_remark]



                df.set_index('SLNO',inplace=True)

                st.table(df)
                st.write('Total Material Supply =',str(sum))

                data1={
                    'SLNO':[1,2,3,4,5,6,7],
                    'Facility Name':['Engineering, Installation Supervision, Commissioning, Project management ','Preventive maintenance during warranty','1 year extended warranty','Material Handling at Site','Installation & Commissioning Utilities',
                                    'Transit insurance and Site insurance','Site Project Office'],
                    'UOM':['NOS']*7,
                    'QTY':[1]*7,
                    'Optimized Cost':[engg_services,prev_main,ext_war,mat_han,ins_comm,ins,site_proj]
                    }
                
                df1 = pd.DataFrame(data1)
                df1.set_index('SLNO',inplace=True)
                
                total=df1['Optimized Cost'].sum()
                sum1=sum+total

                cont15=(engg_services/sum1)*100
                cont16=(prev_main/sum1)*100
                cont17=(df1.loc[3, 'Optimized Cost']/total)*100
                cont18=(df1.loc[4, 'Optimized Cost']/total)*100
                cont19=(df1.loc[5, 'Optimized Cost']/total)*100
                cont20=(df1.loc[6, 'Optimized Cost']/total)*100
                cont21=(df1.loc[7, 'Optimized Cost']/total)*100

                tup_optimisedcost1=[cont15,cont16,cont17,cont18,cont19,cont20,cont21]
                df1['%_contributor']=tup_optimisedcost1
                df1['Optimization Remarks']=[engg_services_remark,prev_main_remark,ext_war_remark,mat_han_remark
                                            ,ins_comm_remark,ins_remark,site_proj_remark]

                st.table(df1)
                st.write('Total Services =',str(total))
                st.write('Total Supply+Services =',str(sum1))

                

        if nav=="Download":            
            xlsm_name=Customer
            customer_definition_df=customer_definition()
            
            conn = psycopg2.connect(database="BOM_Automation", user="postgres", password="admin", host="localhost", port="5432")
            cur = conn.cursor()
            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Chilled Water (Minus)' GROUP BY package;")
            chilledwater = cur.fetchone()
            package,totalprice=chilledwater
            totalprice=int(totalprice)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Treated Water' GROUP BY package;")
            treatedwater = cur.fetchone()
            package,totalprice1=treatedwater
            totalprice1=int(totalprice1)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Compressed air' GROUP BY package;")
            compressedair = cur.fetchone()
            package,totalprice2=compressedair
            totalprice2=int(totalprice2)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'HVAC' GROUP BY package;")
            hvac = cur.fetchone()
            package,totalprice3=hvac
            totalprice3=int(totalprice3)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Purging System' GROUP BY package;")
            purgingsystem = cur.fetchone()
            package,totalprice4=purgingsystem
            totalprice4=int(totalprice4)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Gas Handling System' GROUP BY package;")
            gashandlingsystem = cur.fetchone()
            package,totalprice5=gashandlingsystem
            totalprice5=int(totalprice5)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Pit Drain' GROUP BY package;")
            pitdrain = cur.fetchone()
            package,totalprice6=pitdrain
            totalprice6=int(totalprice6)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Engine Exhaust System' GROUP BY package;")
            engineexhaustsystem = cur.fetchone()
            package,totalprice7=engineexhaustsystem
            totalprice7=int(totalprice7)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Acoustics' GROUP BY package;")
            acoustics = cur.fetchone()
            package,totalprice8=acoustics
            totalprice8=int(totalprice8)

            cur.execute("SELECT package, SUM(totalcostprice) AS total_price FROM combined WHERE package = 'Sliding rail' GROUP BY package;")
            slidingrail = cur.fetchone()
            package,totalprice9=slidingrail
            totalprice9=int(totalprice9)

            cur.execute("select sum(nvc) from summary_services;")
            engg_services = cur.fetchone()
            sum=engg_services[0]
            engg_services=int(sum)
                        
            cur.close()

            Analyzergasextraction=st.session_state['Analyzergasextraction']
            Sealing=st.session_state['Sealing']
            misc=st.session_state['misc']
            bms=st.session_state['bms']   
            cfs_remark=st.session_state['cfs_remark']
            twds_remark=st.session_state['twds_remark']
            cads_remark=st.session_state['cads_remark']
            hvac_remark=st.session_state['hvac_remark']
            ps_remark=st.session_state['ps_remark']
            ghs_remark=st.session_state['ghs_remark']
            cpds_remark=st.session_state['cpds_remark']
            ss_age=st.session_state['ss_age']
            ees_remark=st.session_state['ees_remark']
            tc_remark=st.session_state['tc_remark']
            srs_remark=st.session_state['srs_remark']
            seal_remark=st.session_state['seal_remark']
            misc_remark=st.session_state['misc_remark']
            bms_remark=st.session_state['bms_remark']
            ext_war=st.session_state['ext_war']
            mat_han=st.session_state['mat_han']
            ins_comm=st.session_state['ins_comm']
            ins=st.session_state['ins']
            site_proj=st.session_state['site_proj']
            engg_services_remark=st.session_state['engg_services_remark']
            prev_main_remark=st.session_state['prev_main_remark']
            ext_war_remark=st.session_state['ext_war_remark']
            mat_han_remark=st.session_state['mat_han_remark']
            ins_comm_remark=st.session_state['ins_comm_remark']
            ins_remark=st.session_state['ins_remark']
            site_proj_remark=st.session_state['site_proj_remark']


            ##df1
            data={
                'SLNO':[1,2,3,4,5,6,7,8,9,10,11,12,13,14],
                'Facility Name':['Cooling fluid system for Test Bed Utilities','Treated water distribution system for Test Bed Utilities','Compressed air distribution system for Test Bed Utilities','HVAC system for Test Bed Utilities','Purging system for Test Bed Utilities',
                                    'Gas handling system for Test Bed Utilities','Condensate + Pit drainage system for Test Bed Utilities','Scavenging system (Analyzer gas extraction) for Test Bed Utilities',
                                    'Exhaust Extraction System for Test Bed Utilities','Thermal control (Doors, Windows, Lining, shutter, etc.) for Test Bed Utilities','Sliding rail system for Test Bed Utilities',
                                    'Sealing for Test Bed Utilities','Misc. for Test Bed Utilities','Building Management System for Test Bed Utilities'],
                'UOM':['NOS']*14,
                'QTY':[1]*14,
                'Optimized Cost':[totalprice,totalprice1,totalprice2,totalprice3,totalprice4,totalprice5,totalprice6,Analyzergasextraction,
                                totalprice7,totalprice8,totalprice9,Sealing,misc,bms]
                }

            df = pd.DataFrame(data)

            sum=df['Optimized Cost'].sum()           
            ##used to find value for Preventive maintenance during warranty in df2
            prev_main=(sum*3)/100
            
            cont1=(totalprice/sum)*100
            cont2=(totalprice1/sum)*100
            cont3=(totalprice2/sum)*100
            cont4=(totalprice3/sum)*100
            cont5=(totalprice4/sum)*100
            cont6=(totalprice5/sum)*100
            cont7=(totalprice6/sum)*100
            cont8=(df.loc[7, 'Optimized Cost']/sum)*100
            cont9=(totalprice7/sum)*100
            cont10=(totalprice8/sum)*100
            cont11=(totalprice9/sum)*100
            cont12=(df.loc[11, 'Optimized Cost']/sum)*100
            cont13=(df.loc[12, 'Optimized Cost']/sum)*100
            cont14=(df.loc[13, 'Optimized Cost']/sum)*100            

            tup_optimisedcost=[cont1,cont2,cont3,cont4,cont5,cont6,cont7,cont8,cont9,cont10,cont11,cont12,cont13,cont14]
            df['%_contributor']=tup_optimisedcost
            df['Optimization Remarks']=[cfs_remark,twds_remark,cads_remark,hvac_remark,ps_remark,
                                        ghs_remark,cpds_remark,
                                        ss_age,ees_remark,tc_remark,srs_remark,seal_remark,misc_remark,bms_remark]

            df.set_index('SLNO',inplace=True)

            data1={
                'SLNO':[1,2,3,4,5,6,7],
                'Facility Name':['Engineering, Installation Supervision for Services, Commissioning for Services, Project management for Services','Preventive maintenance during warranty for Services','1 year extended warranty for Services','Material Handling at Site for Services','Installation & Commissioning Utilities for Services',
                                    'Transit insurance and Site insurance for Services','Site Project Office for Services'],
                'UOM':['NOS']*7,
                'QTY':[1]*7,
                'Optimized Cost':[engg_services,prev_main,ext_war,mat_han,ins_comm,ins,site_proj]
                }
            
            df1 = pd.DataFrame(data1)
            df1.set_index('SLNO',inplace=True)
            
            total=df1['Optimized Cost'].sum()
            sum1=sum+total

            cont15=(engg_services/sum1)*100
            cont16=(prev_main/sum1)*100
            cont17=(df1.loc[3, 'Optimized Cost']/total)*100
            cont18=(df1.loc[4, 'Optimized Cost']/total)*100
            cont19=(df1.loc[5, 'Optimized Cost']/total)*100
            cont20=(df1.loc[6, 'Optimized Cost']/total)*100
            cont21=(df1.loc[7, 'Optimized Cost']/total)*100

            tup_optimisedcost1=[cont15,cont16,cont17,cont18,cont19,cont20,cont21]
            df1['%_contributor']=tup_optimisedcost1
            df1['Optimization Remarks']=[engg_services_remark,prev_main_remark,ext_war_remark,mat_han_remark
                                        ,ins_comm_remark,ins_remark,site_proj_remark]
            overall_summary_df=pd.concat([df,df1],axis=0)
            total_material_services = pd.DataFrame({
            'Facility Name': ['Total Services'],
            'UOM': ['NOS'],
            'QTY': [1],
            'Optimized Cost': [total],
            '%_contributor': [''],
            'Optimization Remarks': ['Total material service cost']
        })

            total_services = pd.DataFrame({
            'Facility Name': ['Total Supply+Services'],
            'UOM': ['NOS'],
            'QTY': [1],
            'Optimized Cost': [sum],
            '%_contributor': [''],
            'Optimization Remarks': ['Total services cost']
        })
            total_supply_services = pd.DataFrame({
            'Facility Name': ['Total Supply+Services'],
            'UOM': ['NOS'],
            'QTY': [1],
            'Optimized Cost': [sum1],
            '%_contributor': [''],
            'Optimization Remarks': ['Total Supply and Service cost']
        })
            df11.drop(['_selectedRowNodeInfo'],axis=1, inplace=True)
            customer_details_df=df11
            customer_details_df.reset_index(drop=True, inplace=True)
            

            overall_summary_df = pd.concat([overall_summary_df, total_material_services, total_services,total_supply_services])           
            overall_summary_df.reset_index(drop=True, inplace=True)

            combined_df = combined_data()
            combined_df=combined_df.sort_values("SN",ascending=True)
            
            electrical_df = electrical_data()
            electrical_df=electrical_df.sort_values("SN",ascending=True)
            
            summary_services_df = summary_services_data()
            summary_services_df=summary_services_df.sort_values('SN',ascending=True)
            summary_services_df.fillna('')
            

            total_nvc=summary_services_df['NVC'].sum()
            
            last_slno = summary_services_df['SN'].iloc[-1]
            total_nvc1 = pd.DataFrame({'SN':[(last_slno+1)], 
            'Service_item': ['Total'],
            'Selection': [''],
            'NVC': [total_nvc],
            'Remarks': ['Total NVC cost']})
            summary_services_df=pd.concat([summary_services_df,total_nvc1])
            summary_services_df=summary_services_df.sort_values("SN",ascending=True)
            
            
            # Create an ExcelWriter object to write multiple DataFrames to a single file
            excel_writer = pd.ExcelWriter('Sales_bid_dashboard.xlsx', engine='xlsxwriter')
            
            
            customer_details_df.to_excel(excel_writer, sheet_name='Project_details', index=False)
            overall_summary_df.to_excel(excel_writer, sheet_name='Overall_Summary', index=False)
            combined_df.to_excel(excel_writer, sheet_name='Combined', index=False)
            electrical_df.to_excel(excel_writer, sheet_name='Electrical_BOM', index=False)
            summary_services_df.to_excel(excel_writer, sheet_name='Summary_Services', index=False)

            
            # Save and close the ExcelWriter object
            excel_writer.save()

            # Read the saved Excel file as binary data
            with open('Sales_bid_dashboard.xlsx', 'rb') as file:
                data = file.read()

            # Encode the binary data as base64
            b64 = base64.b64encode(data).decode()

            # Create a download link for the combined file
            href = f'<a href="data:application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;base64,{b64}" download="{xlsm_name}">Click here to download</a>'
            st.markdown(href, unsafe_allow_html=True)

elif option1=='Update customer project Details':
    df_Cd=customer_definition()
    df_Cd = df_Cd.sort_values('Offer_no', ascending=True)
    gd = GridOptionsBuilder.from_dataframe(df_Cd)
    # gd.configure_pagination(enabled=True)
    gd.configure_default_column(editable=True)
    gd.configure_pagination(paginationAutoPageSize=True)
    gd.configure_selection(selection_mode="single", use_checkbox=True)
    gd.configure_grid_options(domLayout='normal')
    gridoptions = gd.build()
    grid_table=AgGrid(df_Cd,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,custom_css=custom_css,
                    allow_unsafe_jscode=True,theme='material')
    sel_row = grid_table['selected_rows']
    if sel_row:
        dfn=pd.DataFrame(sel_row)
        a1=dfn['Offer_no'][0]
        a2=dfn['Project'][0]
        a3=dfn['Customer'][0]
        ##a4 = pd.to_datetime(dfn['Date_of_offer'][0])  # Convert the value to datetime object
        a4 = dfn['Date_of_offer'][0]
        a5=dfn['No_of_Testbeds'][0]
        a6=dfn['Revision'][0]
        a7=dfn['Status'][0]
        a8=dfn['Result']

        button_label = "Edit the data"
        options_form = st.form(key='form2', clear_on_submit=True)
        Offer_no = a1 
        Project = options_form.text_input("Enter the project detials", value=a2)
        Customer = options_form.text_input("Enter the Customer details", value=a3)
        Date_of_offer = options_form.text_input("Enter the Date of offer", value=a4)
        No_of_Testbeds= options_form.text_input("Enter the No of Test_Beds", value=a5)
        Revision= options_form.number_input("Enter the Revision number", value=a6)
        Status=options_form.selectbox("Select Offer status",options=['Under_Process','Submitted'],index=['Under_Process','Submitted'].index(a7))
        Result=options_form.selectbox("Select the Result",options=['Win','Lose','Waiting for Result'],index=['Win','Lose','Waiting for Result'].index(a8.iloc[0]))
        
         

        button_press = options_form.form_submit_button(
        label=f"{button_label}")

        if button_press == True:
            try:
                update_customer_definition(Offer_no,Project,Customer,Date_of_offer,No_of_Testbeds,
                                Revision,Status,Result)
                st.success("Successfully Updated")
                time.sleep(.2)
                st.experimental_rerun() 
            except (Exception, psycopg2.DatabaseError) as error:                      
                error_message = "Warning: {}".format(str(error))
                st.warning(error_message)  
        
elif option1=='Delete customer project Details':
    df_Cd=customer_definition()
    df_Cd = df_Cd.sort_values('Offer_no', ascending=True)
    gd = GridOptionsBuilder.from_dataframe(df_Cd)
    # gd.configure_pagination(enabled=True)
    gd.configure_default_column(editable=True)
    gd.configure_pagination(paginationAutoPageSize=True)
    gd.configure_selection(selection_mode="single", use_checkbox=True)
    gd.configure_grid_options(domLayout='normal')
    gridoptions = gd.build()
    grid_table=AgGrid(df_Cd,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,custom_css=custom_css,
                    allow_unsafe_jscode=True,theme='material')
    sel_row = grid_table['selected_rows']
    X = st.selectbox(label="Do you want to delete?",options=['Select','YES', 'NO'])
    btn = st.button("Delete")
    selected_row = grid_table["selected_rows"]   
    if selected_row and X=='YES':
    
            if btn:    
                try:   
                    delete_customer_definition(str(selected_row[0]['Offer_no']))
                    st.success("Successfully Deleted")                
                    time.sleep(.2)
                    st.experimental_rerun()
                except (Exception, psycopg2.DatabaseError) as error:                      
                    error_message = "Warning: {}".format(str(error))
                    st.warning(error_message)
    if X=='NO':
            st.write("Deletion cancelled.")
    else:
        pass


elif option1=='Insert customer project Details':
    df_Cd=customer_definition()
    df_Cd = df_Cd.sort_values('Offer_no', ascending=True)
    gd = GridOptionsBuilder.from_dataframe(df_Cd)
    # gd.configure_pagination(enabled=True)
    gd.configure_default_column(editable=True)
    gd.configure_pagination(paginationAutoPageSize=True)
    gd.configure_selection(selection_mode="single", use_checkbox=True)
    gd.configure_grid_options(domLayout='normal')
    gridoptions = gd.build()
    grid_table=AgGrid(df_Cd,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,custom_css=custom_css,
                    allow_unsafe_jscode=True,theme='material')
    sel_row = grid_table['selected_rows']

        
    button_label = "Edit the data"
    options_form = st.form(key='form2', clear_on_submit=True)

    Offer_no = options_form.text_input("Enter the Offerno in Numbers")
    Project = options_form.text_input("Enter the project details in Text")
    Customer = options_form.text_input("Enter the Customer details in Text")
    Date_of_offer = options_form.text_input("Enter the Date of offer in Text")
    No_of_Testbeds= options_form.text_input("Enter the No of Test_beds in Text")
    Revision= options_form.text_input("Enter the Revision number in Numbers")
    Status=options_form.selectbox("Select Offer status",options=['Under_Process','Submitted'],key=1,index=0)
    Result=options_form.selectbox("Select the Result",options=['Win','Lose','Waiting for Result'])
    

    button_press = options_form.form_submit_button(
    label=f"{button_label}")

    if button_press == True:
        try:
            add_customer_definition(Offer_no,Project,Customer,Date_of_offer,No_of_Testbeds,
                            Revision,Status,Result)
            st.success("Successfully Updated")
            time.sleep(.2)
            st.experimental_rerun()  
        except (Exception, psycopg2.DatabaseError) as error:                      
            error_message = "Warning: {}".format(str(error))
            st.warning(error_message)



