import psycopg2
from psycopg2 import Error
import pandas as pd 

def conn():
    conn = psycopg2.connect(user="postgres",
                                    password="security@123",
                                    host="localhost",
                                    port="5432",
                                    database="BOM_Automation")

        
    return conn





def insert_com(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty_,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost):
    conn = None

    try:
        conn = psycopg2.connect(user="postgres",
                                      password="security@123",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")
        cursor = conn.cursor()
       
        query = "INSERT INTO combined (SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,Totalqty_,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost) VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}', '{}')".format(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty_,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost)
        
        # query = "INSERT INTO config2 (equipment_id, plant, area, equipment_name, make, model, preventive_maintenance_task, frequency_type, fixed_time_based, fixed_time_based_channel, fixed_time_based_plan_day,fixed_time_for_alarm,fixed_time_based_pre_alert, alarm_generated_at_fixed_time, fixed_time_based_alarm_priority, running_hours_based_hours, running_hours_based_channel, running_hours_based_pre_alert, running_hours_based_alarm_priority, condition_based_channel, condition_based_function,threshold_value_for_conditions,beyond_threshold_for_time_interval,occurrence_beyond_threshold,time_window_of_occurrences,condition_based_value_for_alert, user_to_be_notified, escalation_days, user_to_be_notified_about_escalation, flag_value ) VALUES ({},'{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}',{},'{}',{})".format(id,plant, area,name, make, model, task, freq, fixed_time,fixed_channel,fixed_plan_day,fixed_time_alarm, fixed_pre_alert,alarm_gen_fixed_time,fixed_alarm_priority, running_hours, running_channel, running_pre_alert,running_alarm_priority,condition_channel, condition_function, threshold_value,threshold_time,occurrence,occurrence_time, condition_value_alert,user, esc_days,esc_user,flag)
        
        cursor.execute(query)
        conn.commit()
        conn.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

def edit_data_comb(SN,TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost):

    try:
        connection=conn()
        cursor = connection.cursor()
        query = ("UPDATE combined SET TypeofFacility='{}',Area='{}',Testcell={},Package='{}',Application='{}',Item_Selection={},Optional='{}',Item_Name='{}',Specification='{}',Size_='{}',Category='{}',Make='{}',Model='{}',Qty={},TotalSetofQty={},TotalQty={},UnitRateSupply='{}',Discount={},UnitRateInst={},PurchaseFrom='{}',P_F_perc='{}',Freight_perc='{}',DiscountedAmount='{}',Custom='{}',Total_tax='{}',Packing_F_w='{}',Freight='{}',TotalLogistics='{}',UnitLandedCost='{}',TotalCostPrice='{}',Remarks_Pre_sales='{}',CommentsbySP='{}',Comments_2021_07_25='{}',Flange_Qty='{}',Totalflangeqty='{}',Unitcost='{}',Total='{}',GasketQty={},Unitcost_1='{}',TotalCost='{}',Nutboltqty={},totalqty_={},Unitcost_2='{}',Total_Cost_1='{}',Total_1='{}',Pipesurfacearea='{}',Paintpricepersqmtr='{}',Totalpaintprice='{}',ElbowQty={},UnitCost_='{}',TotalCost_='{}',Unitrateinstallation='{}',Totalinstallationcost='{}' where SN = {}".format(TypeofFacility,Area,Testcell,Package,Application,Item_Selection,Optional,Item_Name,Specification,Size_,Category,Make,Model,Qty,TotalSetofQty,TotalQty,UnitRateSupply,Discount,UnitRateInst,PurchaseFrom,P_F_perc,Freight_perc,DiscountedAmount,Custom,Total_tax,Packing_F_w,Freight,TotalLogistics,UnitLandedCost,TotalCostPrice,
                                    Remarks_Pre_sales,CommentsbySP,Comments_2021_07_25,Flange_Qty,Totalflangeqty,Unitcost,Total,GasketQty,Unitcost_1,TotalCost,Nutboltqty,
                                    Totalqty,Unitcost_2,Total_Cost_1,Total_1,Pipesurfacearea,Paintpricepersqmtr,Totalpaintprice,ElbowQty,UnitCost_,TotalCost_,Unitrateinstallation,Totalinstallationcost,SN))
        cursor.execute(query)
        connection.commit()
        connection.close()
    except (Exception, psycopg2.DatabaseError) as error:
        print("error",error)


def delete_comb(SN):

    conn= None
    rows_deleted = 0
    try:
        conn = psycopg2.connect(user="postgres",
                                      password="security@123",
                                      host="localhost",
                                      port="5432",
                                      database="BOM_Automation")

    
        cursor = conn.cursor()
        cursor.execute(
            'DELETE FROM combined WHERE SN = {}'. format(SN))
       
        rows_deleted = cursor.rowcount
        conn.commit()
        conn.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

    finally:
        if conn is not None:
            conn.close()
    return rows_deleted

def combined_data():


    connection=conn()
    cursor = connection.cursor()
    cursor.execute("select * from combined")
    column_names= ['SN','TypeofFacility','Area','Testcell', 'Package','Application','Item_Selection','Optional','Item_Name','Specification','Size_','Category','Make','Model',
'UOM','Qty','TotalSetofQty','TotalQty','UnitRateSupply','Discount','UnitRateInst','PurchaseFrom','P_F_perc','Freight_perc','DiscountedAmount','Custom','Total_tax','Packing_F_w','Freight',
'TotalLogistics','UnitLandedCost','TotalCostPrice','Remarks_Pre_sales','CommentsbySP','Comments_2021_07_25','Flange_Qty','Totalflangeqty','Unitcost','Total','GasketQty',
'Unitcost_1','TotalCost','Nutboltqty','Totalqty','Unitcost_2', 'Total_Cost_1','Total_1','Pipesurfacearea','Paintpricepersqmtr','Totalpaintprice', 'ElbowQty','UnitCost_',
'TotalCost_','Unitrateinstallation','Totalinstallationcost']
    df_C= pd.DataFrame(cursor.fetchall(),columns=column_names)
  

    return df_C

def electrical_data():
    connection=conn()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM electrical_bom")


    column_names= ['SN','Package','Category','Area','PanelName','ItemHead', 'ItemName','ItemSelection','NoofPanels','NoofMCCBACB','NoofMPCB','NoofVFDSoft starteretc',
 'TotalNoofcableruns','FEEDERType','ITEMDESCRIPTIONS','Load(kW)', 'FullLoadCurrent','MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY','MAKE','ModelNo', 'APPLICATION','UOM',
 'QTY','TOTALQTY','UnitRateSupply','Discount', 'PurchaseFrom','P&F%','Freight%','DiscountedAmount','Custom','TotalLogistics','UnitLandedCost','TotalCostPrice','UnitSalesPrice',
 'TotalSalesPrice', 'UnitUpliftCostVsSales','Remark']
    df_E=pd.DataFrame(cursor.fetchall(),columns=column_names)

    return df_E

def add_elec_add(SN,Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                 FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                 TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark):
    
    connection=None
    try:
        connection=conn()
        cursor = connection.cursor()
        query  = "INSERT INTO electrical_bom (SN,Package, Category, Area, PanelName, ItemHead,ItemName,ItemSelection,NoofPanels,noofmccbacb,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,load_kw, FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY, MAKE, ModelNo,APPLICATION, UOM, QTY, TOTALQTY, UnitRateSupply, Discount,PurchaseFrom, p_f_p, freight_, DiscountedAmount, Custom,TotalLogistics, UnitLandedCost,TotalCostPrice, UnitSalesPrice,TotalSalesPrice, UnitUpliftCostVsSales, Remark) VALUES ({},'{}','{}','{}','{}','{}','{}','{}',{},{},{},{},'{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}',{},{},{},{},{},{},{},{},{},{},{},{},{},{},{})".format(Package,Category,Area,PanelName,ItemHead,ItemName,ItemSelection,NoofPanels,NoofMCCBACB,NoofMPCB,NoofVFDSoftstarteretc,TotalNoofcableruns,FEEDERType,ITEMDESCRIPTIONS,LoadKW,
                                 FullLoadCurrent,MINIMUMBREAKERSIZINGCABLECURRENTCAPACITY,make,ModelNo,Application,Uom,Qty,TotalQty,UnitRateSupply,Discount,PurchaseFrom,PF,Freight,DiscountedAmount,Custom,TotalLogistics,UnitLandedCost,
                                 TotalCostPrice,Unitsalesprice,Totalsalesprice,UnitUpliftCostVsSales,Remark,SN)
        cursor.execute(query)
        connection.commit()
        connection.close()

    except (Exception, psycopg2.DatabaseError) as error:
        print(error)

