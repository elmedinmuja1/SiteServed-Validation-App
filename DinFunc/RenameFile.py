import pandas as pd
import os,json,shutil,re
from datetime import date,datetime
from DinFunc import JsonToList
# import JsonToList



# ============================== SETTINGS
# Load Headers JSON
Headers_json_fp = os.path.join(os.getcwd(), 'SSheaders.json') ## filepath to headers json
SiteServed_Columns = JsonToList.JsonToList(Headers_json_fp) # headers

# Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

VideoMetrics = SiteServed_Columns["SSVideoMetrics"]             # Video Metrics 


# Rename the file with metrics avaliable
def rename_with_details(dataframe,filepath):

    Metric_deatils = ''

###### Is Delivery Data present? 
    result_clicks = dataframe['Clicks'].notna().any() # Booleon for values present  in Clicks
    result_Imp = dataframe['Impressions'].notna().any() # Booleon for values present in Impressions

# Store details in metric_details
    if result_Imp and result_clicks: 
        Metric_deatils += ' _Delivery'
    elif not result_Imp and not result_clicks:
        Metric_deatils += '_Viewability'


# Is Video data present?
    result_Videos = dataframe[VideoMetrics].notna().any().any()

# add to metric_details
    if result_Videos:
        Metric_deatils += ' _Video'


## custom actions
    CustomActions_DF = pd.read_excel(filepath,usecols='AE:AN') # custom dataframe
    result_CustomActions = dataframe.notna().any().any()

# add to metric_details
    if result_CustomActions:
        Metric_deatils += ' _Custom Actions'   


    ## get file path + filename(SPECIAL char removed) + metric deatils + date + file extension (xlsx.)

    filesplit = os.path.splitext(os.path.basename(filepath))
    split_Filename = filesplit[0]
    split_FileExt = filesplit[1]
    # renamed_original_filename = f"[Original] {split_Filename}"
    today = date.today()


    original_copy_path = os.path.join(os.path.dirname(filepath), f"[ORIGINAL] {os.path.basename(filepath)}")
    shutil.copy2(filepath, original_copy_path)  # copy2 preserves metadata
    print(f"Copy of original file created: \n\t{original_copy_path}")

    # remove special characters
    NewfileName = os.path.dirname(filepath) + '\\' + re.sub(r'[!@#$%^&*]', '', split_Filename) + Metric_deatils + datetime.now().strftime("%Y.%m.%d") + split_FileExt
    # original_file = os.path.dirname(filepath) + '\\'+ renamed_original_filename

    print(f"File Renamed to:\n\t{NewfileName}")
   # Change Name
    shutil.move(filepath, NewfileName) # save it as newfile name

# test_fp = r'C:\Users\Elmedin.Muja\OneDrive - insidemedia.net\Desktop\0workFunctions\PRODUCTION\Site Served App\SiteServedValidationApp\TestingFiles\Site Served File _ Some data.xlsx'

# rename_with_details(pd.read_excel(test_fp),test_fp)