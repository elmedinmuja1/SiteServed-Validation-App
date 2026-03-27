## Check the headers of the dataframe are correct

import os,json,pandas as pd
from DinFunc import JsonToList
# import JsonToList

# ============================== SETTINGS
Headers_json_fp = os.path.join(os.getcwd(), 'SSheaders.json') ## filepath to headers json
SiteServed_Columns = JsonToList.JsonToList(Headers_json_fp) # headers

## Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)


# Set Variables for reference
DeliveryMetrics = SiteServed_Columns["SSDelivery"]              
Data_Starts = settings["SiteServedSettings"]["Data_Starts"]
SiteServedHeaders = SiteServed_Columns["SSHeaders"]  
Start_Column = settings["SiteServedSettings"]["Start_Column"] # Data starts in column B
End_Column = settings["SiteServedSettings"]["End_Column"] # Data ends at Column AE
SkipRows = settings["SiteServedSettings"]["skiprows"] # Data starts at row 16, Headers at 15


def VerifyHeaders(filepath):

# Load file to dataframe
    dataframe = pd.read_excel(filepath,skiprows=SkipRows,usecols=range(Start_Column,End_Column))


# set up dataframe and headers
    dfheaders = dataframe.columns # headers from dataframe
    lowered_headers  = [item.lower() for item in SiteServedHeaders] # lowercase all items in the list to avoid errors

# record info
    # incorrect_count = 0 
    incorrect_list = []


    for headers in dfheaders: # for each headers in the dataframe
        if headers.lower() not in lowered_headers: # if its not in the official list
            # incorrect_count += 1 # record, add to count
            incorrect_list.append(headers) # store column name


# return True if 0, False if count > 0, notify count and erroneous headers
    if incorrect_list:
        print(f"{len(incorrect_list)} incorrect headers detected:\n\t* " + "\n\t* ".join(incorrect_list))
        return False
    else:
        return True,dataframe




# test_fp = r'C:\Users\Elmedin.Muja\OneDrive - insidemedia.net\Desktop\0workFunctions\PRODUCTION\Site Served App\SiteServedValidationApp\TestingFiles\Site Served File _ Some data.xlsx'
# VerifyHeaders(test_fp)