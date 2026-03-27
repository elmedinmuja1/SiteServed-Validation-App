import pandas as pd
from DinFunc import JsonToList
import os,json



# ============================== SETTINGS
# Load Headers JSON
Headers_json_fp = os.path.join(os.getcwd(), 'SSheaders.json') ## filepath to headers json
SiteServed_Columns = JsonToList.JsonToList(Headers_json_fp) # headers


# Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)
CustomActionsMetrics = SiteServed_Columns["SSCustomActions"]
NewsletterOpens = CustomActionsMetrics[26]
NewsletterSends = CustomActionsMetrics[27]
CampaignDetails = SiteServed_Columns["SSCampaignDetails"]       # basic campaign columns
Data_Starts = settings["SiteServedSettings"]["Data_Starts"]



def VerifyCustomActionsMetrics(df):

    Newsletter_status = False
    # if both metrics are not in the file, # skip this check
    if NewsletterOpens not in df.columns and NewsletterSends not in df.columns:
        pass 

    else:
    ## Verify Custom Actions; Newsletter sends > opens
        Valid_Newsletter_Status = (
                df[NewsletterSends] > df[NewsletterOpens]
        )
        # print(df[NewsletterSends] > df[NewsletterOpens])

        if Valid_Newsletter_Status.all() == True:
            Newsletter_status = True
            print(f"Do Newsletter metrics meet the requirement? \n\t{Newsletter_status}")
            # print(f"Do CustomAction metrics meet the requirement? \n\t{Valid_Newsletter_Status.all()}")

        else:
            false_rows = df.index[~Valid_Newsletter_Status] # Compile rows that do not meet the requirements
            false_rows.tolist() # convert to list
            Newsletter_Indexes_Adjusted = [x + Data_Starts for x in false_rows] # adds the number of rows skips to adjust to reflect an SS template


            print("Rows that do not satisfy the CustomAction Requirements:\n\t", Newsletter_Indexes_Adjusted)

# ## Add Dataframe to Error File

#             # Create dataframe
#                 CustomActions_DF = df[CampaignDetails]

#             # import to Excel within the same folder the data file is selected from
#                 CustomActions_DF = CustomActions_DF.loc[false_rows] # minimize DF to only false rows metadata
                
#             # append dataframe to delivery tab
#                 with pd.ExcelWriter(ErrorsPage, mode='a', engine='openpyxl') as writer:
#                     CustomActions_DF.to_excel(writer, sheet_name='Custom Actions Errors', index=True)
