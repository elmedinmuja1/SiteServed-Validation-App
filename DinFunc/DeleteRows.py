import pandas as pd
import json,os,openpyxl
from DinFunc import JsonToList
import xlwings as xw

# ======================================= SETTINGS

# Load fields from JSON
json_file_path = os.path.join(os.getcwd(), 'SSheaders.json') ## create filepath to Headers.Json; must be in cwd
SiteServed_Columns = JsonToList.JsonToList(json_file_path) # headers

# Load settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

# Variables
    # SkipRows = settings["SiteServedSettings"]["skiprows"]
    TabName = settings["SiteServedSettings"]["Tab_Name"]
    # Data_starts = settings["SiteServedSettings"]["Data_Starts"]
# ======================================= SETTINGS


def Deleterows(filepath,indexList):

    # Create Workbook and worksheet objects
    wb = openpyxl.load_workbook(filepath)
    ws = wb[TabName]

    for row_idx in indexList[::-1]:
        # print(row_idx)
        ws.delete_rows(row_idx)


    wb.save(filepath)
    wb.close()


# rowindex = [25,26,29]
# fp = r'C:\Users\Elmedin.Muja\OneDrive - insidemedia.net\Desktop\0workFunctions\Site Served Scripts\SiteServedValidationApp\TestingFiles\Site Served File _ Some data - Copy.xlsx'

# Deleterows(fp,rowindex)