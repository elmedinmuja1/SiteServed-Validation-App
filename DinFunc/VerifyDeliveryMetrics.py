from DinFunc import JsonToList
import os,json
import pandas as pd

# ============================== SETTINGS
Headers_json_fp = os.path.join(os.getcwd(), 'SSheaders.json') ## filepath to headers json
SiteServed_Columns = JsonToList.JsonToList(Headers_json_fp) # headers

## Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)


# Set Variables for reference
DeliveryMetrics = SiteServed_Columns["SSDelivery"]              
Data_Starts = settings["SiteServedSettings"]["Data_Starts"]




def VerifyDeliveryMetrics(dataframe):
    pass

    # Turn on/off
    to_exel = 0

    # Boolean Status
    Video_Status = False
    Delivery_Status = False
    CustomActions_Status = False

    
# If no Impressions(not uncommon); Verification not required
    if dataframe[DeliveryMetrics[1]].isnull().all(): 
        print(f"Verification for Delivery not required. Only one metric avaliable for Delivery")
        return

    else:

        Valid_Delivery_Status = (
                dataframe[DeliveryMetrics[0]] > dataframe[DeliveryMetrics[1]]
        )
        # print(dataframe[DeliveryMetrics[0]] > dataframe[DeliveryMetrics[1]])

# return to user
        if Valid_Delivery_Status.all() == True: # if Delivery meets requirements
            Delivery_Status = True # set boolean to True
            print(f"Do Delivery metrics meet the requirement? \n\t{Delivery_Status}")
        else:
# report erroned rows
            false_rows = dataframe.index[~Valid_Delivery_Status] # Compile rows that do not meet the requirements
            false_rows.tolist() # convert to list
            Delivery_Indexes_Adjusted = [x + Data_Starts for x in false_rows] # adds the number of rows skips to adjust to reflect an SS template

# Print flagged rows to user and show Dataframe
            print("Rows that do not satisfy the Delivery Requirements:\n\t", Delivery_Indexes_Adjusted)

    