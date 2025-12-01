import psycopg2
import streamlit as st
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

default_path = os.getcwd()
image=Image.open(default_path+"/AVL.png")


st.set_page_config(layout="wide")




custom_css = {
    ".ag-paging-panel": {"align-items": "baseline",
    "display": "flex"}
    }

# --- USER AUTHENTICATION ---
names     = ["AVLBigData"]
usernames = ["AVLBigdata"]

file_path = Path(__file__).parent / "hashed_pw.pkl"
with file_path.open("rb") as file:
    hashed_passwords = pickle.load(file)

authenticator = stauth.Authenticate(names, usernames, hashed_passwords,"sss","wwww",cookie_expiry_days=120)
   

name, authentication_status, username = authenticator.login("Login","main")

if authentication_status == False:
    st.error("Username/password is incorrect")

if authentication_status == None:
    st.warning("Please enter your username and password")



if authentication_status == True:

    image = Image.open(default_path+"\AVL.png")
    st.sidebar.image(image,width = 250)
    st.sidebar.title(f"Welcome {name}")
    authenticator.logout("Logout", "sidebar")
    nav =st.sidebar.radio("Navigation",["Combined","Electrical BOM","Summary services","Overall Summary"])

    conn = psycopg2.connect(
            database="BOM_Automation",
            user="postgres",
            password="security@123",
            host="localhost",
            port="5432"
        )
    

    cur= conn.cursor()
    
    if nav == "Combined":


        funct = st.selectbox(label="Select the changes", options = ['View Combined Table details','Update Combined Table details','Delete Combined Table details','Add Combined Table details'])
        

    
        if funct == 'View Combined Table details':
            
            df_C=combined_data()
            df_C = df_C.sort_values('SN', ascending=True)
            gd = GridOptionsBuilder.from_dataframe(df_C)
            # gd.configure_pagination(enabled=True)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
            gd.configure_grid_options(domLayout='normal')
            gridoptions = gd.build()
            grid_table=AgGrid(df_C,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                            allow_unsafe_jscode=True,theme='material')
        if funct == 'Add Combined Table details':
            df_C=combined_data()
            df_C = df_C.sort_values('SN', ascending=True)
            gd = GridOptionsBuilder.from_dataframe(df_C)
            # gd.configure_pagination(enabled=True)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
            gd.configure_grid_options(domLayout='normal')
            gridoptions = gd.build()
            grid_table=AgGrid(df_C,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                            allow_unsafe_jscode=True,theme='material')
            options_form = st.form("options_form")
            SN = options_form.text_input("Enter SN")
            TypeofFacility=options_form.selectbox("Enter Type of Facility",options=['G','T'],key='1') 
            Area = options_form.text_input("Enter Area") 
            Testcell = options_form.selectbox("Enter the Test Cell Area",options=[0,1,2,3,4],key='2') 
            Package = options_form.selectbox("Enter Package",options=['Chilled Water (Minus)', 'Cooling Water', 'Compressed air','Compressed Air', 'HVAC', 'Purging System', 'Pit Drain','Engine Exhaust System', 'Treated Water', 'Acoustics', 'Grating','Sliding rail', 'False Ceiling', 'Glycol filling system','Chilled Water (Positive)', 'Gas Handling System'],key='3') 
            Application = options_form._selectbox("Enter Application",options=['Chiller Station', 'Filling Station', 'Buffer Station','Supply Pump Station', 'Return Pump Station', 'Main Header','Main Header Ring', 'TC- 1', 'TC- 2', 'TC- 3', 'TC- 4','TC- 5', 'PCD-1&2', 'PCD-1&2 + SR-1&2', 'Cooling Station','Terrace', 'Compressed air connection', 'Up to Air Receiver Tank','Booster arrangement', 'From Tank to TF','Fuel Supply Pneumatic System & Spares', 'Chilled & Cooling Water Pneumatic System', 'Spares','Exhaust High Temperature Valve', 'Pneumatic Valves Supply','SR Equipment Connection', 'AR Equipment Connection','TC Equipment Connection', 'TC- 1 Equipment Connection','TC- 2 Equipment Connection', 'TC- 3 Equipment Connection','TC- 4 Equipment Connection', 'CR Connection', 'Technical floor ventilation', 'Soak Room Purging', 'Soak Room Ventilation', 'Fresh AHU', 'Recirculation AHU', 'Gas rooms scavenging', 'Test cells purging', 'CVS blower', 'After dilution', 'Main Line', 'Humidifier make \nup water', 'Chiller make-up water connections', 'Walls', 'Ceiling', 'Condensate drain', 'Before dilution', 'MR + ER', 'Chequer Plate', 'Grating', 'Humidifier + Chiller + CT make \nup water','Chamber Humidifier + Chiller + CT make \nup water', 'ACS','Spare', 'Air Washer connections', 'Vehicle movement','CR Ceiling', 'Glycol line', 'Glycol water solution','Glycol water solution line', 'Treated water line','Calibration gas supply','Fittings for Gas Panels, Purge, and Vent','Emergency shutdown system', 'By-pass arrangement','Gas Alarm System', 'Gas Management System', 'Installation'],key='4')
            Item_Selection = options_form._selectbox("Enter Item_Selection",options=[0,1],key='5')
            Optional = options_form._selectbox("Enter Optional",options=['Y','N'],key='6')
            Item_Name = options_form.text_input("Enter Item_Name")
            Specification = options_form.text_input("Enter Specification")
            Size_ = options_form.text_input("Enter Size_")
            Category = options_form.selectbox("Enter Category",options=['Equipment', 'Instrumentation', 'Valves & Filters','Piping & Ducting', 'Installation', 'Fabrication', 'Others','Piping & ducting', 'Fabrication item'],key='7')
            Make = options_form.text_input("Enter Make")
            Model = options_form.text_input("Enter Model")
            Qty = options_form.text_input("Enter Qty")
            TotalSetofQty = options_form.text_input("Enter TotalSetofQty")
            TotalQty  = options_form.text_input("Enter TotalQty")
            UnitRateSupply = options_form.text_input("Enter UnitRateSupply")
            Discount = options_form.text_input("Enter Discount")
            UnitRateInst =  options_form.text_input("Enter UnitRateInst")
            PurchaseFrom = options_form.text_input("Enter PurchaseFrom")
            P_F_perc  = options_form.text_input("Enter P&F%")      
            Freight_perc = options_form.text_input("Enter Freight_perc") 
            DiscountedAmount = options_form.text_input("Enter DiscountedAmount")
            Custom = options_form.text_input("Enter Custom")
            Total_tax = options_form.text_input("Enter Total_tax")
            Packing_F_w  = options_form.text_input("Enter Packing_F_w") 
            Freight = options_form.text_input("Enter Freight")
            TotalLogistics = options_form.text_input("Enter TotalLogistics")
            UnitLandedCost = options_form.text_input("Enter UnitLandedCost")
            TotalCostPrice = options_form.text_input("Enter TotalCostPrice")
            Remarks_Pre_sales = options_form.text_input("Enter Remarks_Pre_sales")
            CommentsbySP = options_form.text_input("Enter CommentsbySP")
            Comments_2021_07_25 = options_form.text_input("Enter Comments_2021_07_25")
            Flange_Qty = options_form.text_input("Enter Flange_Qty")
            Totalflangeqty = options_form.text_input("Enter Totalflangeqty")
            Unitcost = options_form.text_input("Enter Unitcost")
            Total = options_form.text_input("Enter Total")
            GasketQty = options_form.text_input("Enter GasketQty")
            Unitcost_1 = options_form.text_input("Enter Unitcost_1")
            TotalCost = options_form.text_input("Enter TotalCost")
            Nutboltqty = options_form.text_input("Enter Nutboltqty")
            Totalqty = options_form.text_input("Enter Totalqty")
            Unitcost_2 = options_form.text_input("Enter Unitcost_2")
            Total_Cost_1 = options_form.text_input("Enter Total_Cost_1")
            Total_1 = options_form.text_input("Enter Total_1")
            Pipesurfacearea = options_form.text_input("Enter Pipesurfacearea")
            Paintpricepersqmtr = options_form.text_input("Enter Paintpricepersqmtr")
            Totalpaintprice = options_form.text_input("Enter Totalpaintprice")
            ElbowQty = options_form.text_input("Enter ElbowQty")
            UnitCost_ = options_form.text_input("Enter UnitCost_")
            TotalCost_ = options_form.text_input("Enter TotalCost_")
            Unitrateinstallation = options_form.text_input("Enter Unitrateinstallation")
            Totalinstallationcost = options_form.text_input("Enter Totalinstallationcost")

            add_data = options_form.form_submit_button()
            if add_data:
                    st.success("successfully submitted")
                    insert_com(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost)
                
                    time.sleep(.2)

                    st.experimental_rerun()
            else :
                pass

        if funct == 'Delete Combined Table details':

            df_C=combined_data()
            df_C = df_C.sort_values('SN', ascending=True)
            gd = GridOptionsBuilder.from_dataframe(df_C)
            # gd.configure_pagination(enabled=True)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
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
                
                        delete_comb(str(selected_row[0]['SN']))
                        st.success("Successfully Deleted")
                        
                        time.sleep(.2)

                        st.experimental_rerun()
            if X=='NO':
                    st.write("Deletion cancelled.")
            else:
                pass

        if funct == 'Update Combined Table details':
            df_C=combined_data()
            df_C = df_C.sort_values('SN', ascending=True)
            df_C = df_C.fillna(0)

            gd = GridOptionsBuilder.from_dataframe(df_C)
            # gd.configure_pagination(enabled=True)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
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

                button_label = "Edit the data"
                options_form = st.form(key='form2', clear_on_submit=True)

                SN = options_form.text_input("Enter SN",value=a1)
                TypeofFacility=options_form.selectbox("Enter Type of Facility",options=['G','T'],key='1') 
                Area = options_form.text_input("Enter Area",value=a3) 
                Testcell = options_form.selectbox("Enter the Test Cell Area",options=[0,1,2,3,4],key='2') 
                Package = options_form.selectbox("Enter Package",options=['Chilled Water (Minus)', 'Cooling Water', 'Compressed air','Compressed Air', 'HVAC', 'Purging System', 'Pit Drain','Engine Exhaust System', 'Treated Water', 'Acoustics', 'Grating','Sliding rail', 'False Ceiling', 'Glycol filling system','Chilled Water (Positive)', 'Gas Handling System'],key='3') 
                Application = options_form._selectbox("Enter Application",options=['Chiller Station', 'Filling Station', 'Buffer Station','Supply Pump Station', 'Return Pump Station', 'Main Header','Main Header Ring', 'TC- 1', 'TC- 2', 'TC- 3', 'TC- 4','TC- 5', 'PCD-1&2', 'PCD-1&2 + SR-1&2', 'Cooling Station','Terrace', 'Compressed air connection', 'Up to Air Receiver Tank','Booster arrangement', 'From Tank to TF','Fuel Supply Pneumatic System & Spares', 'Chilled & Cooling Water Pneumatic System', 'Spares','Exhaust High Temperature Valve', 'Pneumatic Valves Supply','SR Equipment Connection', 'AR Equipment Connection','TC Equipment Connection', 'TC- 1 Equipment Connection','TC- 2 Equipment Connection', 'TC- 3 Equipment Connection','TC- 4 Equipment Connection', 'CR Connection', 'Technical floor ventilation', 'Soak Room Purging', 'Soak Room Ventilation', 'Fresh AHU', 'Recirculation AHU', 'Gas rooms scavenging', 'Test cells purging', 'CVS blower', 'After dilution', 'Main Line', 'Humidifier make \nup water', 'Chiller make-up water connections', 'Walls', 'Ceiling', 'Condensate drain', 'Before dilution', 'MR + ER', 'Chequer Plate', 'Grating', 'Humidifier + Chiller + CT make \nup water','Chamber Humidifier + Chiller + CT make \nup water', 'ACS','Spare', 'Air Washer connections', 'Vehicle movement','CR Ceiling', 'Glycol line', 'Glycol water solution','Glycol water solution line', 'Treated water line','Calibration gas supply','Fittings for Gas Panels, Purge, and Vent','Emergency shutdown system', 'By-pass arrangement','Gas Alarm System', 'Gas Management System', 'Installation'],key='4')
                Item_Selection = options_form._selectbox("Enter Item_Selection",options=[0,1],key='5')
                Optional = options_form._selectbox("Enter Optional",options=['Y','N'],key='6')
                Item_Name = options_form.text_input("Enter Item_Name",value=a9)
                Specification = options_form.text_input("Enter Specification",value=a10)
                Size_ = options_form.text_input("Enter Size_",value=a11)
                Category = options_form.selectbox("Enter Category",options=['Equipment', 'Instrumentation', 'Valves & Filters','Piping & Ducting', 'Installation', 'Fabrication', 'Others','Piping & ducting', 'Fabrication item'],key='7')
                Make = options_form.text_input("Enter Make",value=a13)
                Model = options_form.text_input("Enter Model",value=a14)
                Qty = options_form.text_input("Enter Qty",value=a15)
                TotalSetofQty = options_form.text_input("Enter TotalSetofQty",value=a16)
                TotalQty  = options_form.text_input("Enter TotalQty",value=a17)
                UnitRateSupply = options_form.text_input("Enter UnitRateSupply",value=18)
                Discount = options_form.text_input("Enter Discount",value=a19)
                UnitRateInst =  options_form.text_input("Enter UnitRateInst",value=a20)
                PurchaseFrom = options_form.text_input("Enter PurchaseFrom",value=a21)
                P_F_perc  = options_form.text_input("Enter P&F%",value=a22)      
                Freight_perc = options_form.text_input("Enter Freight_perc",value=a23) 
                DiscountedAmount = options_form.text_input("Enter DiscountedAmount",value=a24)
                Custom = options_form.text_input("Enter Custom",value=a25)
                Total_tax = options_form.text_input("Enter Total_tax",value=a26)
                Packing_F_w  = options_form.text_input("Enter Packing_F_w",value=a27) 
                Freight = options_form.text_input("Enter Freight",value=a28)
                TotalLogistics = options_form.text_input("Enter TotalLogistics",value=a29)
                UnitLandedCost = options_form.text_input("Enter UnitLandedCost",value=a30)
                TotalCostPrice = options_form.text_input("Enter TotalCostPrice",value=a31)
                Remarks_Pre_sales = options_form.text_input("Enter Remarks_Pre_sales",value=a32)
                CommentsbySP = options_form.text_input("Enter CommentsbySP",value=a33)
                Comments_2021_07_25 = options_form.text_input("Enter Comments_2021_07_25",value=a34)
                Flange_Qty = options_form.text_input("Enter Flange_Qty",value=a35)
                Totalflangeqty = options_form.text_input("Enter Totalflangeqty",value=a36)
                Unitcost = options_form.text_input("Enter Unitcost",value=a37)
                Total = options_form.text_input("Enter Total",value=a38)
                GasketQty = options_form.text_input("Enter GasketQty",value=a39)
                Unitcost_1 = options_form.text_input("Enter Unitcost_1",value=a40)
                TotalCost = options_form.text_input("Enter TotalCost",value=a41)
                Nutboltqty = options_form.text_input("Enter Nutboltqty",value=a42)
                Totalqty = options_form.text_input("Enter Totalqty",value=43)
                Unitcost_2 = options_form.text_input("Enter Unitcost_2",value=a44)
                Total_Cost_1 = options_form.text_input("Enter Total_Cost_1",value=a45)
                Total_1 = options_form.text_input("Enter Total_1",value=a46)
                Pipesurfacearea = options_form.text_input("Enter Pipesurfacearea",value=a47)
                Paintpricepersqmtr = options_form.text_input("Enter Paintpricepersqmtr",value=a48)
                Totalpaintprice = options_form.text_input("Enter Totalpaintprice",value=a49)
                ElbowQty = options_form.text_input("Enter ElbowQty",value=a50)
                UnitCost_ = options_form.text_input("Enter UnitCost_",value=a51)
                TotalCost_ = options_form.text_input("Enter TotalCost_",value=a52)
                Unitrateinstallation = options_form.text_input("Enter Unitrateinstallation",value=a53)
                Totalinstallationcost = options_form.text_input("Enter Totalinstallationcost",value=a54)

                button_press = options_form.form_submit_button(
                label=f"{button_label}")
            
                if button_press == True:

                    edit_data_comb(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost)
                    st.success("Successfully Updated")

                    time.sleep(.2)

                    st.experimental_rerun()


                
    if nav == "Electrical BOM":

        funct = st.selectbox(label="Select the changes", options = ['View Electrical BOM Details','Update Electrical BOM','Delete Electrical BOM','Insert Electriocal BOM'],key="000")
        
        if funct == 'View Electrical BOM Details':
            df_E=electrical_data()
            gd = GridOptionsBuilder.from_dataframe(df_E)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
            gd.configure_grid_options(domLayout='normal')
            gridoptions = gd.build()
            grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                            allow_unsafe_jscode=True,theme='material')
            
        if funct == "Insert Electriocal BOM":
            df_E=electrical_data()
            gd = GridOptionsBuilder.from_dataframe(df_E)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
            gd.configure_grid_options(domLayout='normal')
            gridoptions = gd.build()
            grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                            allow_unsafe_jscode=True,theme='material')
            options_form = st.form("options_form")
            SN = options_form.text_input("Enter SN")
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
            NoofPanels = options_form.text_input("Enter No of Panels")
            NoofMCCBACB = options_form.text_input("Enter No of MCCBACB")
            NoofMPCB = options_form.text_input("Enter No of MPCB")
            NoofVFDSoftstarteretc = options_form.text_input("Enter No ofVFD Soft starteretc")
            TotalNoofcableruns = options_form.text_input("Enter Total No of cable runs")
            FEEDERType = options_form.text_input("Enter FEEDER Type")
            ITEMDESCRIPTIONS = options_form.text_input("Enter Item Descriptions")
            LoadKW = options_form.text_input("Enter the Load")
            FullLoadCurrent = options_form.text_input("Enter the Full Load Current")
            MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY  = options_form.text_input("Enter Min Breaker Sizing cable current capacity")
            make = options_form.text_input("Enter the Make")
            ModelNo= options_form.text_input("Enter model no")
            Application = options_form.text_input("Enter Application")
            Uom =  options_form.text_input("Enter the Uom")
            Qty = options_form.text_input("Enter the Qty")
            TotalQty = options_form.text_input("Enter Total Qty")
            UnitRateSupply  = options_form.text_input("Enter Unit Rate Supply")      
            Discount = options_form.text_input("Enter Discount")
            PurchaseFrom = options_form.text_input("Enter Purchase from")
            PF = options_form.text_input("Enter the Purchase freight percentage")
            Freight = options_form.text_input("Enter Freight percentage")
            DiscountedAmount = options_form.text_input("Enter the Discounted Amount")
            Custom = options_form.text_input("Enter Custom")
            TotalLogistics = options_form.text_input("Enter Total Logistics")
            UnitLandedCost = options_form.text_input("Enter the Unit landed Cost")
            TotalCostPrice= options_form.text_input("Enter Total Cost Price")
            Unitsalesprice = options_form.text_input("Enter the unit sales price")
            Totalsalesprice = options_form.text_input("Enter Total sales price")
            UnitUpliftCostVsSales = options_form.text_input("Enter Unit uplift cost vs sales")
            Remark = options_form.text_input("Enter Remark")
           

            add_data = options_form.form_submit_button()
            if add_data:
                    
                    add_elec_add(SN,Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                 FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                 TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark)
                    st.success("successfully submitted")
                  
                
                    time.sleep(.2)
                    

                    st.experimental_rerun()
            else :
                pass


           
                
            



        if funct == "Update Electrical BOM":

            df_E=electrical_data()
            gd = GridOptionsBuilder.from_dataframe(df_E)
            gd.configure_default_column(editable=True)
            gd.configure_pagination(paginationAutoPageSize=True)
            gd.configure_selection(selection_mode="multiple", use_checkbox=True)
            gd.configure_grid_options(domLayout='normal')
            gridoptions = gd.build()
            grid_table=AgGrid(df_E,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,height=1000,custom_css=custom_css,
                            allow_unsafe_jscode=True,theme='material')


        
             

        

    if nav == "Summary services":



        cur.execute("SELECT * FROM summary_services")
        column_names=['SN', 'Service Item', 'Selection', 'NVC', 'Remarks']
        df_S= pd.DataFrame(cur.fetchall(),columns=column_names)

        gd = GridOptionsBuilder.from_dataframe(df_S)
        gd.configure_pagination(enabled=True)
        gd.configure_default_column(editable=True)
        gd.configure_selection(selection_mode="multiple", use_checkbox=True)
        gd.configure_grid_options(domLayout='normal')
        gridoptions = gd.build()
        grid_table=AgGrid(df_S,gridOptions=gridoptions,update_mode=GridUpdateMode.SELECTION_CHANGED,
                          allow_unsafe_jscode=True,theme='material')
        

    if nav == 'Overall Summary':

        def conn():
            conn = psycopg2.connect(user="postgres",
                                            password="security@123",
                                            host="localhost",
                                            port="5432",
                                            database="BOM_Automation")

                
            return conn
        
        connection=conn()
        cursor = connection.cursor()
        query = "SELECT SUM(COALESCE(discountedamount, 0)) FROM combined"
        a=cursor.execute(query)
        st.write(a)
        connection.commit()
        connection.close()

       

        st.write("Total Sum",a)
     
       