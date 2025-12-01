import pandas as pd
import streamlit as st
import numpy as np


def summary(data,data_,data__):



	df=pd.DataFrame()
	df['Description']=['Panel Cabinets - Rittal',
	'Power Cables',
	'Lighting & Sockets',
	'PLC + SCADA Control System with HMI and Control Cables',
	'Earthing', 
	'Installation Material (Cable Tray, Brackets, Thimbles, Lugs, Conduits, etc.)',
	'Inst. & commissioning',
	'UPS 200kVA for Emission System',
	'Harmonic filter',
	'CCTV System',
	'Walkie - Talkie & PA System',
	'wireless LAN networking','Fire Detection System',
	'Gas Detection System',
	'Fire Suppression System Watermist Type',
	'Fire Suppression System Sprinkler',
	'Fire Suppression for Panel'
	]
	df['Optimised Cost']=[data.loc[(data['Category'] == 'Electrical') & (data['Item Head'] == 'Panel'), 'Total Cost Price'].sum(),data.loc[(data['Category'] == 'Electrical') & (data['Item Head'] == "Cables"), 'Total Cost Price'].sum(),data.loc[(data['Category'] == "Lighting & Sockets") & (data['Item Head'] != 'Inst. & Commissioning')]['Total Cost Price'].sum(),data.loc[(data['Category'] == "PLC") & (data['Item Head'] != 'Inst. & Commissioning')]['Total Cost Price'].sum(),data.loc[(data['Category'] == "Earthing") & (data['Item Head'] != 'Inst. & Commissioning')]['Total Cost Price'].sum(),data.loc[(data['Category'] == "Electrical") & (data['Item Head'] == 'Inst. material')]['Total Cost Price'].sum(),data.loc[(data['Package'] == "Electrical & System Integ.") & (data['Item Head'] == 'Inst. & Commissioning')]['Total Cost Price'].sum(),data.loc[(data['Category'] == "UPS") & (data['Item Head'] != 'Inst. & Commissioning')]['Total Cost Price'].sum(),data.loc[(data['Category'] == "AHF") & (data['Item Head'] != 'Inst. & Commissioning')]['Total Cost Price'].sum(),data.loc[(data['Category'] == "CCTV System")]['Total Cost Price'].sum(),data.loc[(data['Category'] == "PA System")]['Total Cost Price'].sum(),data.loc[(data['Category'] == "Wirless Lan N/W")]['Total Cost Price'].sum(),data.loc[(data['Package'] == "Safety System") & (data['Category'] == 'Fire Detection')]['Total Cost Price'].sum(),data.loc[(data['Package'] == "Safety System") & (data['Category'] == 'Gas Detection')]['Total Cost Price'].sum(),data.loc[(data['Package'] == "Safety System") & (data['Category'] == 'Water mist')]['Total Cost Price'].sum(),data.loc[(data['Package'] == "Safety System") & (data['Category'] == 'Sprinkler System')]['Total Cost Price'].sum(),data.loc[(data['Package'] == "Safety System") & (data['Category'] == 'CO2 based suppression system')]['Total Cost Price'].sum()]
	df1=pd.DataFrame()
	df1['Description']=['Cooling fluid system',
	'Treated water distribution system',
	'Compressed air distribution system',
	'HVAC system',
	'Purge system',
	'Gas handling system',
	'Condensate + Pit drainage system',
	'Scavenging system (Analyzer gas extraction)',
	'Exhaust extraction system',
	'Thermal control (Doors, Windows, Lining, shutter, etc.)',
	'Glycol filling system',
	'Sliding rail system',
	'Sealing'
	]

	df1["Optimised Cost"]=[data_.loc[(data_['Package'] == "Chilled Water (Minus)")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Treated Water")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Compressed Air") | (data_['Package'] == "Compressed air")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "HVAC")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Purging System")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Gas Handling System")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Pit Drain")]['Total Cost Price'].sum(),662551,data_.loc[(data_['Package'] == "Engine Exhaust System")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Acoustics")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Glycol filling system")]['Total Cost Price'].sum(),data_.loc[(data_['Package'] == "Sliding rail")]['Total Cost Price'].sum(),1980000]
	df['Package']=['Electrical',
	'Electrical',
	'Electrical',
	'Electrical',
	'Electrical',
	'Electrical',
	'Electrical',
	'Electrical',
	'AHF',
	'CCTV',
	'Communication',
	'LAN',
	'Fire Detection',
	'Gas Detection',
	'Water mist',
	'Sprinkler',
	'CO2'
	]
	dfE=df.groupby(['Package']).sum()
	dfE=dfE.reset_index()
	new_rows=[{"Description":'Electrical Power & Control system',"Optimised Cost":dfE.loc[dfE['Package'] =='Electrical']['Optimised Cost'].sum()},
			{"Description":'Fire Detection System',"Optimised Cost":dfE.loc[dfE['Package'] =='Fire Detection']['Optimised Cost'].sum()},
			{"Description":'Gas Detection System',"Optimised Cost":dfE.loc[dfE['Package'] =='Gas Detection']['Optimised Cost'].sum()},
			{"Description":'Fire Suppression System (Water Mist) for TC',"Optimised Cost":dfE.loc[dfE['Package'] =='Water mist']['Optimised Cost'].sum()},
			{"Description":'Fire Suppression System (CO2 based) for Electrical Panel',"Optimised Cost":dfE.loc[dfE['Package'] =='CO2']['Optimised Cost'].sum()},
			{"Description":'Fire Suppression System (Sprinkler) for CR & TF & GR',"Optimised Cost":dfE.loc[dfE['Package'] =='Sprinkler']['Optimised Cost'].sum()},
			{"Description":'CCTV System',"Optimised Cost":dfE.loc[dfE['Package'] =='CCTV']['Optimised Cost'].sum()},
			{"Description":"Wireless LAN Networking System","Optimised Cost":dfE.loc[dfE['Package'] =='LAN']['Optimised Cost'].sum()},
			{"Description":"Communication (PA System+ Walkey Talky)","Optimised Cost":dfE.loc[dfE['Package'] =='Communication']['Optimised Cost'].sum()},
			{"Description":"Harmonic filter (APFC pannel)","Optimised Cost":dfE.loc[dfE['Package'] =='AHF']['Optimised Cost'].sum()},
			{"Description":"Misc.","Optimised Cost":7500000},
			{"Description":"Building Management System","Optimised Cost":6000000}]
	df1 = df1.append(new_rows, ignore_index=True)
	df1['UOM']="Nos"
	df1["Qty"]=1
	df['Optimised Cost'] = df['Optimised Cost'].astype(float)


	df1["%contributor"]=((df1['Optimised Cost'] / df1['Optimised Cost'].sum()))
	df1['Optimization Remarks'] = ''
	df1["%contributor"]=df1["%contributor"]


	data__['NVC'].iloc[12]=data__.loc[data__['Service Item'] =='Total']['NVC'] = data__['NVC'][0:12].sum()


	df2=pd.DataFrame()
	df2['Services']=["Engineering, Installation Supervision, Commissioning, Project management",
	"Preventive maintenance during warranty",
	"1 year extended warranty",
	"Material Handling at Site",
	"Installation & Commissioning Utilities",
	"Transit insurance and Site insurance",
	"Site Project Office"
	]
	df2["UOM"]="nos"
	df2["Qty"]=1
	df2["Optimized Cost"]= pd.Series()

	df2.loc[df2["Services"] == "Engineering, Installation Supervision, Commissioning, Project management", "Optimized Cost"] = data__['NVC'].iloc[12]
	df2.loc[df2["Services"] == "Preventive maintenance during warranty", "Optimized Cost"] = (df1['Optimised Cost'].sum() * 3)/100
	
	return(df1,df2)


    


