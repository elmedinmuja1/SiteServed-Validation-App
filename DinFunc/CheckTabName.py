import os,json


## settings Json load
with open('settings.json','r') as file:
    settings = json.load(file)

Tabname = settings["SiteServedSettings"]["Tab_Name"]

# check if the tabname exists
def check_tab_exists(file_path):
    import pandas as pd,openpyxl

    # Load the sheet names from the Excel file
    excel_file = openpyxl.load_workbook(file_path)
    sheet_names = excel_file.sheetnames

    # Check if 'site served' exists in the sheet names, ignoring case
    return any(sheet.lower() == Tabname.lower() for sheet in sheet_names)
    
# aa = check_tab_exists(r'C:\Users\Elmedin.Muja\OneDrive - insidemedia.net\Desktop\0workFunctions\PRODUCTION\Site Served Scripts\SiteServedValidationApp\TestingFiles\Site Served File _ Wrong Tabname.xlsx')
# print(aa)