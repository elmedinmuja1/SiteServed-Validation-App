import pandas as pd
import json,os,openpyxl
from DinFunc import JsonToList
import xlwings as xw


# Load fields from JSON
json_file_path = os.path.join(os.getcwd(), 'SSheaders.json') ## create filepath to Headers.Json; must be in cwd
SiteServed_Columns = JsonToList.JsonToList(json_file_path) # headers

# Load settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

# Clean up file, prep for Baseline Upload
def cleanUp(filepath):
    

    ServiceFp = filepath
    ServiceFn = os.path.basename(ServiceFp) ## filename only
    ServiceDir = os.path.dirname(ServiceFp) ## directory w/o filename
    # print(ServiceFp,ServiceFn,ServiceDir)

# settings
    SkipRows = settings["SiteServedSettings"]["skiprows"]
    TabName = settings["SiteServedSettings"]["Tab_Name"]
    Data_starts = settings["SiteServedSettings"]["Data_Starts"]
    Start_Column = settings["SiteServedSettings"]["Start_Column"]
    End_Column = settings["SiteServedSettings"]["End_Column"]
    # StartRow = settings["SiteServedSettings"]["StartRow"]

# Columns
    # VideoMetrics = SiteServed_Columns["SSVideoMetrics"]             # Video Metrics 
    # CampaignDetails = SiteServed_Columns["SSCampaignDetails"]       # Campaign Detials
    

# Load Dataframe; 

    df = pd.read_excel(ServiceFp,
                skiprows= SkipRows,             # starts at the headers level
                usecols=range(Start_Column,End_Column),            # 0 = A, 1 - 43 = B = AE
                engine='openpyxl',               
                sheet_name=TabName              
                    )  

# Create Dataframe of blank rows
    df_all_nan = df[df.isna().all(axis=1)]
    # print(df_all_nan)

# Create a list of indexes from the blanks
    list_of_blank_indexes = df[df.isna().all(axis=1)].index.tolist()
    # print(list_of_blank_indexes)

# Sort the list in descending order
    list_of_blank_indexes.sort(reverse=True)
    del_indexes = [x + Data_starts for x in list_of_blank_indexes]

# Create Workbook and worksheet objects
    wb = openpyxl.load_workbook(ServiceFp)
    ws = wb[TabName]

# Delte all rows after max row; clear any lingering data
    for row_idx in range(ws.max_row+1,5000):
        ws.delete_rows(row_idx)
 
# Delete row in reverse order
    for row_idx in sorted(del_indexes,reverse=True):
        ws.delete_rows(row_idx)

# save changes
    wb.save(ServiceFp)
    wb.close()


