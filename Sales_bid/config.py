import psycopg2
from psycopg2 import Error
import pandas as pd 
import streamlit as st
import time

def conn():
    conn = psycopg2.connect(user="postgres",
                                    password="admin",
                                    host="localhost",
                                    port="5432",
                                    database="BOM_Automation")

        
    return conn


def customer_definition():
    connection=conn()
    cursor = connection.cursor()
    cursor.execute("select * from customer_definition")
    column_names= ['Offer_no','Project','Customer','Date_of_offer','No_of_Testbeds',
							   'Revision','Status','Result']
    df_C= pd.DataFrame(cursor.fetchall(),columns=column_names)
    return df_C

def update_customer_definition(Offer_no,Project,Customer,Date_of_offer,No_of_Testbeds,
							   Revision,Status,Result):
    connection = None
    try:
        connection=conn()
        cursor = connection.cursor()
        query = ("UPDATE customer_definition SET Project='{}',Customer='{}',Date_of_offer='{}',No_of_Testbeds='{}',Revision={},Status='{}', Result='{}' where Offer_no ={}").format(Project,Customer,Date_of_offer,No_of_Testbeds,Revision,Status,Result,Offer_no)

        cursor.execute(query)
        connection.commit()
        connection.close()
    except (Exception, psycopg2.DatabaseError) as error:
      if error:
            print("error",error)
            st.error("Error: Please recheck the updated datas are of same datatype as mentioned in the description")
            time.sleep(5) 

def delete_customer_definition(Offer_no):

    conn= None
    rows_deleted = 0
    try:
        conn = psycopg2.connect(user="postgres",
                                      password="admin",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")

    
        cursor = conn.cursor()
        cursor.execute(
            'DELETE FROM customer_definition WHERE Offer_no = {}'. format(Offer_no))
       
        rows_deleted = cursor.rowcount
        conn.commit()
        conn.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
        st.error('Warning {}'.format(error))
        time.sleep(5)

    finally:
        if conn is not None:
            conn.close()
    return rows_deleted

def add_customer_definition(Offer_no,Project,Customer,Date_of_offer,No_of_Testbeds,Revision,Status,Result):
    
    connection=None
    try:
        connection=conn()
        cursor = connection.cursor()
        query = "INSERT INTO customer_definition (Offer_no, Project, Customer, Date_of_offer, No_of_Testbeds, Revision, Status, Result) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
        values = (Offer_no, Project, Customer, Date_of_offer, No_of_Testbeds, Revision, Status, Result)

        cursor.execute(query, values)
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the added datas are of same datatype as mentioned in the description")
            time.sleep(5)


def insert_com(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty_,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost):
    connection = None

    try:
        connection = conn()
        cursor = connection.cursor()      
        query = "INSERT INTO combined (SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,Totalqty_,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost) VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}')".format(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty_,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost)

        cursor.execute(query)
        connection.commit()
        cursor.execute("ALTER TABLE combined DROP COLUMN sn")
        connection.commit()
        cursor.execute("ALTER TABLE combined ADD COLUMN sn SERIAL")
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the added datas are of same datatype as mentioned in the description")
            time.sleep(5)

def edit_data_comb(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost):
    connection = None
    
    try:
        connection=conn()
        cursor = connection.cursor()
        query = ("UPDATE combined SET TypeofFacility='{}',Area='{}',Testcell={},Package='{}',Application='{}',Item_Selection={},Optional='{}',Item_Name='{}',Specification='{}',Size_='{}',Category='{}',Make='{}',Model='{}',Qty={},TotalSetofQty={},TotalQty={},UnitRateSupply={},Discount={},UnitRateInst={},PurchaseFrom={},P_F_perc={},Freight_perc={},DiscountedAmount={},Custom={},Total_tax={},Packing_F_w={},Freight={},TotalLogistics={},UnitLandedCost={},TotalCostPrice={},Remarks_Pre_sales='{}',CommentsbySP='{}',Comments_2021_07_25='{}',Flange_Qty={},Totalflangeqty={},Unitcost={},Total={},GasketQty={},Unitcost_1={},TotalCost={},Nutboltqty={},totalqty_={},Unitcost_2={},Total_Cost_1={},Total_1={},Pipesurfacearea={},Paintpricepersqmtr={},Totalpaintprice={},ElbowQty={},UnitCost_={},TotalCost_={},Unitrateinstallation={},Totalinstallationcost={} where SN = {}".format(TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost,SN))
        cursor.execute(query)
        connection.commit()
        connection.close()
    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the updated datas are of same datatype as mentioned in the description")
            time.sleep(5)

def delete_comb(SN):

    conn= None
    rows_deleted = 0
    try:
        conn = psycopg2.connect(user="postgres",
                                      password="admin",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")

    
        cursor = conn.cursor()
        cursor.execute(
            'DELETE FROM combined WHERE SN = {}'. format(SN))
       
        rows_deleted = cursor.rowcount
        conn.commit()
        conn.commit()
        cursor.execute("ALTER TABLE combined DROP COLUMN sn")
        conn.commit()
        cursor.execute("ALTER TABLE combined ADD COLUMN sn SERIAL")

        conn.commit()
        conn.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
        st.error('Warning {}'.format(error))
        time.sleep(5)

    finally:
        if conn is not None:
            conn.close()
    return rows_deleted

def combined_data():


    connection=conn()
    cursor = connection.cursor()
    cursor.execute("select * from combined")
    column_names= ['TypeofFacility','Area','Testcell', 'Package','Application','Item_Selection','Optional','Item_Name','Specification','Size_','Category','Make','Model',
'UOM','Qty','TotalSetofQty','TotalQty','UnitRateSupply','Discount','UnitRateInst','PurchaseFrom','P_F_perc','Freight_perc','DiscountedAmount','Custom','Total_tax','Packing_F_w','Freight',
'TotalLogistics','UnitLandedCost','TotalCostPrice','Remarks_Pre_sales','CommentsbySP','Comments_2021_07_25','Flange_Qty','Totalflangeqty','Unitcost','Total','GasketQty',
'Unitcost_1','TotalCost','Nutboltqty','Totalqty','Unitcost_2', 'Total_Cost_1','Total_1','Pipesurfacearea','Paintpricepersqmtr','Totalpaintprice', 'ElbowQty','UnitCost_',
'TotalCost_','Unitrateinstallation','Totalinstallationcost','SN']
    
    df_C= pd.DataFrame(cursor.fetchall(),columns=column_names)
    new_columns = ['SN'] + [col for col in df_C.columns if col != 'SN']

    df_C = df_C.reindex(columns=new_columns)
  

    return df_C

def electrical_data():
    connection=conn()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM electrical_bom")


    column_names= ['Package','Category','Area','PanelName','ItemHead', 'ItemName','ItemSelection','NoofPanels','NoofMCCBACB','NoofMPCB','NoofVFDSoft starteretc',
 'TotalNoofcableruns','FEEDERType','ITEMDESCRIPTIONS','Load(kW)', 'FullLoadCurrent','MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY','MAKE','ModelNo', 'APPLICATION','UOM',
 'QTY','TOTALQTY','UnitRateSupply','Discount', 'PurchaseFrom','P&F%','Freight%','DiscountedAmount','Custom','TotalLogistics','UnitLandedCost','TotalCostPrice','UnitSalesPrice',
 'TotalSalesPrice', 'UnitUpliftCostVsSales','Remark','SN']
    df_E=pd.DataFrame(cursor.fetchall(),columns=column_names)
    new_columns = ['SN'] + [col for col in df_E.columns if col != 'SN']

    df_E = df_E.reindex(columns=new_columns)

    return df_E

def add_elec_add(SN,Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                 FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                 TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark):
    
    connection=None
    try:
        connection=conn()
        cursor = connection.cursor()
        query  = "INSERT INTO electrical_bom (SN,Package, Category, Area, PanelName, ItemHead,ItemName,ItemSelection,NoofPanels,noofmccbacb,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,load_kw, FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY, MAKE, ModelNo,APPLICATION, UOM, QTY, TOTALQTY, UnitRateSupply, Discount,PurchaseFrom, p_f_p, freight_, DiscountedAmount, Custom,TotalLogistics, UnitLandedCost,TotalCostPrice, UnitSalesPrice,TotalSalesPrice, UnitUpliftCostVsSales, Remark) VALUES ('{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(SN,Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                 FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                 TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark)
        cursor.execute(query)
        connection.commit()
        cursor.execute("ALTER TABLE electrical_bom DROP COLUMN sn")
        connection.commit()
        cursor.execute("ALTER TABLE electrical_bom ADD COLUMN sn SERIAL")

        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the added datas are of same datatype as mentioned in the description")
            time.sleep(5)

def edit_elec_bom(SN, Package, Category, Area, PanelName, ItemHead, ItemName, ItemSelection, NoofPanels, NoofMCCBACB, NoofMPCB, NoofVFDSoftstarteretc, TotalNoofcableruns, FEEDERType, ITEMDESCRIPTIONS, LoadKW,
                  FullLoadCurrent, MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY, make, ModelNo, Application, Uom, Qty, TotalQty, UnitRateSupply, Discount, PurchaseFrom, PF, Freight, DiscountedAmount, Custom, TotalLogistics, UnitLandedCost,
                  TotalCostPrice, Unitsalesprice, Totalsalesprice, UnitUpliftCostVsSales, Remark):
    connection = None

    try:
        connection = conn()
        cursor = connection.cursor()
        query = """UPDATE electrical_bom SET Package='{}', Category='{}', Area='{}', PanelName='{}', ItemHead='{}', ItemName='{}', ItemSelection='{}', NoofPanels={}, NoofMCCBACB={}, NoofMPCB={}, NoofVFDSoftstarteretc={}, TotalNoofcableruns='{}', FEEDERType='{}', ITEMDESCRIPTIONS='{}', Load_KW={}, FullLoadCurrent={}, MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY={}, make='{}', ModelNo='{}', Application='{}', Uom='{}', Qty={}, TotalQty={}, UnitRateSupply={}, Discount={}, PurchaseFrom={}, p_f_p={}, Freight_={}, DiscountedAmount={}, Custom={}, TotalLogistics={}, UnitLandedCost={}, TotalCostPrice={}, Unitsalesprice={}, Totalsalesprice={}, UnitUpliftCostVsSales={}, Remark='{}' WHERE SN={}""".format(
            Package, Category, Area, PanelName, ItemHead, ItemName, ItemSelection, NoofPanels, NoofMCCBACB, NoofMPCB, NoofVFDSoftstarteretc, TotalNoofcableruns, FEEDERType, ITEMDESCRIPTIONS, LoadKW,
            FullLoadCurrent, MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY, make, ModelNo, Application, Uom, Qty, TotalQty, UnitRateSupply, Discount, PurchaseFrom, PF, Freight, DiscountedAmount, Custom, TotalLogistics, UnitLandedCost,
            TotalCostPrice, Unitsalesprice, Totalsalesprice, UnitUpliftCostVsSales, Remark, SN)       
        cursor.execute(query)
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the updated datas are of same datatype as mentioned in the description")
            time.sleep(5)


def delete_elec_bom(SN):

    connection= None
    rows_deleted = 0
    try:
        connection = psycopg2.connect(user="postgres",
                                      password="admin",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")

    
        cursor = connection.cursor()
        cursor.execute(
            'DELETE FROM electrical_bom WHERE SN = {}'. format(SN))
       
        rows_deleted = cursor.rowcount
        connection.commit()
        cursor.execute("ALTER TABLE electrical_bom DROP COLUMN sn")
        connection.commit()
        cursor.execute("ALTER TABLE electrical_bom ADD COLUMN sn SERIAL")
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
        st.error('Warning {}'.format(error))
        time.sleep(5)

    finally:
        if connection is not None:
            connection.close()
    return rows_deleted

def summary_services_data():
    connection=conn()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM summary_services")
    column_names= ['SN','Service_item','Selection','NVC','Remarks']
    df_S=pd.DataFrame(cursor.fetchall(),columns=column_names)   
    return df_S






def insert_summary(sn,service_item,selection_summ,nvc,remark_summ):
    connection=None
    try:
        connection=conn()
        cursor = connection.cursor()
        query  = "INSERT INTO summary_services (SN,Service_item, Selection, NVC, Remarks) VALUES ({},'{}','{}',{},'{}')".format(sn,service_item,selection_summ,nvc,remark_summ)
        cursor.execute(query)
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the inserted datas are of same datatype as mentioned in the description")
            time.sleep(5)

def update_summary(sn,service_item,selection_summ,nvc,remark_summ):
    connection=None
    try:
        connection=conn()
        cursor = connection.cursor()
        query  = ("UPDATE summary_services SET Service_item='{}', Selection='{}', NVC={}, Remarks='{}' WHERE SN={}".format(service_item,selection_summ,nvc,remark_summ,sn))
        cursor.execute(query)
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        if error:
            print("error",error)
            st.error("Error: Please recheck the updated datas are of same datatype as mentioned in the description")
            time.sleep(5)

def delete_summary(SN):

    connection= None
    rows_deleted = 0
    try:
        connection = psycopg2.connect(user="postgres",
                                      password="admin",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")

    
        cursor = connection.cursor()
        cursor.execute('DELETE FROM summary_services WHERE SN = {}'. format(SN))
       
        rows_deleted = cursor.rowcount
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
        st.error('Warning {}'.format(error))
        time.sleep(5)

    finally:
        if connection is not None:
            connection.close()
    return rows_deleted

def electrical_summary():
    connection= None
    rows_deleted = 0
    try:
        connection = psycopg2.connect(user="postgres",
                                      password="admin",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")

    
        cursor = connection.cursor()

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='Electrical' and itemhead='Panel' group by category,itemhead;")
        cost01 = cursor.fetchone()
        c,i,cost1=cost01
        cost1=int(cost1)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='Electrical' and itemhead='Cables' group by category,itemhead;")
        cost02 = cursor.fetchone()
        c,i,cost2=cost02
        cost2=int(cost2)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='Lighting & Sockets' and itemhead='Inst. & Commissioning' group by category,itemhead;")
        cost03 = cursor.fetchone()
        c,i,cost3=cost03
        cost3=int(cost3)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='PLC' and itemhead='Inst. & Commissioning' group by category,itemhead;")
        cost04 = cursor.fetchone()
        c,i,cost4=cost04
        cost4=int(cost4)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='Earthing' and itemhead='Inst. & Commissioning' group by category,itemhead;")
        cost05 = cursor.fetchone()
        c,i,cost5=cost05
        cost5=int(cost5)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='Electrical' and itemhead='Inst. material' group by category,itemhead;")
        cost06 = cursor.fetchone()
        c,i,cost6=cost06
        cost6=int(cost6)

        cursor.execute("select package,itemhead,sum(totalcostprice) from electrical_bom where package='Electrical & System Integ.' and itemhead='Inst. & Commissioning' group by package,itemhead;")
        cost07 = cursor.fetchone()
        c,i,cost7=cost07
        cost7=int(cost7)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='UPS' and itemhead='Inst. & Commissioning' group by category,itemhead;")
        cost08 = cursor.fetchone()
        c,i,cost8=cost08
        cost8=int(cost8)

        cursor.execute("select category,itemhead,sum(totalcostprice) from electrical_bom where category='AHF' and itemhead='Inst. & Commissioning' group by category,itemhead;")
        cost09 = cursor.fetchone()
        c,i,cost9=cost09
        cost9=int(cost9)

        cursor.execute("select category,sum(totalcostprice) from electrical_bom where category='CCTV System' group by category;")
        cost010 = cursor.fetchone()
        c,cost10=cost010
        cost10=int(cost10)

        cursor.execute("select category,sum(totalcostprice) from electrical_bom where category='PA System' group by category;")
        cost011 = cursor.fetchone()
        c,cost11=cost011
        cost11=int(cost11)

        cursor.execute("select category,sum(totalcostprice) from electrical_bom where category='Wirless Lan N/W' group by category;")
        cost012 = cursor.fetchone()
        c,cost12=cost012
        cost12=int(cost12)

        cursor.execute("select package,category,sum(totalcostprice) from electrical_bom where category='Fire Detection' and package='Safety System' group by package,category;")
        cost013 = cursor.fetchone()
        c,i,cost13=cost013
        cost13=int(cost13)

        cursor.execute("select package,category,sum(totalcostprice) from electrical_bom where category='Gas Detection' and package='Safety System' group by package,category;")
        cost014 = cursor.fetchone()
        c,i,cost14=cost014
        cost14=int(cost14)

        cursor.execute("select package,category,sum(totalcostprice) from electrical_bom where category='Water mist' and package='Safety System' group by package,category;")
        cost015 = cursor.fetchone()
        c,i,cost15=cost015
        cost15=int(cost15)

        cursor.execute("select package,category,sum(totalcostprice) from electrical_bom where category='Sprinkler System' and package='Safety System' group by package,category;")
        cost016 = cursor.fetchone()
        c,i,cost16=cost016
        cost16=int(cost16)

        cursor.execute("select package,category,sum(totalcostprice) from electrical_bom where category='CO2 based suppression system' and package='Safety System' group by package,category;")
        cost017 = cursor.fetchone()
        c,i,cost17=cost017
        cost17=int(cost17)

        connection.commit()
        connection.close()
    except (Exception, psycopg2.DatabaseError) as error:
        print(error)
        st.error('Warning {}'.format(error))
        time.sleep(5)

    finally:
        if connection is not None:
            connection.close()
    return cost1,cost2,cost3,cost4,cost5,cost6,cost7,cost8,cost9,cost10,cost11,cost12,cost13,cost14,cost15,cost16,cost17




    