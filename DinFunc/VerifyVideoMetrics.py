import os,json
from DinFunc import JsonToList


# ============================== SETTINGS
Headers_json_fp = os.path.join(os.getcwd(), 'SSheaders.json') ## filepath to headers json
SiteServed_Columns = JsonToList.JsonToList(Headers_json_fp) # headers


## Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)


# Set Variables for reference
VideoMetrics = SiteServed_Columns["SSVideoMetrics"]           
Data_Starts = settings["SiteServedSettings"]["Data_Starts"]



def VerifyVideoMetrics(dataframe):
    import pandas as pd
    import os
       
    to_exel = 0

# Filter out without data, but keep indexes the same

    # Boolean Status
    Video_Status = False
    Delivery_Status = False
    CustomActions_Status = False

    ######## Verify Video Starts > Video First Quartile > Midpoints > Third Quartiles > Completes
    Valid_Video_Status = (
            (dataframe[VideoMetrics[0]] > dataframe[VideoMetrics[1]]) & # Video Starts > Video First Quartile
            (dataframe[VideoMetrics[1]] > dataframe[VideoMetrics[2]]) & # Video First Quartile > Midpoints
            (dataframe[VideoMetrics[2]] > dataframe[VideoMetrics[3]]) & # Midpoints > Third Quartiles
            (dataframe[VideoMetrics[3]] > dataframe[VideoMetrics[4]])   # Third Quartiles > Completes
)

    # Return status
    if Valid_Video_Status.all() == True: # if sum of all booleans 
        Video_Status = True # set boolean status
        print(f"Do Video metrics meet the requirement? \n\t{Valid_Video_Status.all()}")

    else:
    # Display Erroneous rows
        false_rows = dataframe.index[~Valid_Video_Status] # Compile rows that do not meet the requirements
        false_rows.tolist() # convert to list
        Video_Indexes_Adjusted = [x + Data_Starts for x in false_rows] # adds the number of rows skips to adjust to reflect an SS template

        
# Print flagged rows to user and show Dataframe
        print("Rows that do not satisfy the Video Requirements:\n\t", Video_Indexes_Adjusted)