import pyodbc,os,json
import pandas as pd
from DinFunc import JsonToList,DistinctInSeries,ConnctToSQL




# ====================================== SETTINGS
Client = '' # add to SQL Query
username = 'elmedin.muja@mindshareworld.com'
server = 'ms-na-prod-sql.database.windows.net' 
database = 'MSNA-PRD-Intelligent-Data'

# Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

# Variables from settings
TabName = settings["SiteServedSettings"]["Tab_Name"]
Skip_rows= settings["SiteServedSettings"]["skiprows"]
Start_column = settings["SiteServedSettings"]["Start_Column"]
Max_column = settings["SiteServedSettings"]["End_Column"]
Data_starts = settings["SiteServedSettings"]["Data_Starts"]


# Verify AdServerPlacementNames match Prisma
def VerifyPlacementName_IDs(Datafile_path): # Check PlacementNames(SQL) [SS Template = Placement/Package Number] and Placement/Package Number(SQL) [SS Template = Ad Server Placement ID]

    # Load dataframe from Datafile
    dataframe = pd.read_excel(Datafile_path,
                skiprows= Skip_rows,             # starts at the headers level
                usecols=range(Start_column,Max_column),                    # 0 = A
                engine='openpyxl',      
                sheet_name=TabName) 
    
    # Unique list of PlacementNames from Datafile
    CampaignNames = DistinctInSeries.dfSeries_to_Uniquelist(dataframe,'Campaign Name')
    # Unique Placement Numbers
    PlacementNumber = DistinctInSeries.dfSeries_to_Uniquelist(dataframe,'Ad Server Placement ID') # Ad Server Placement Name
    # Unique Placement Names
    PlacementNames = DistinctInSeries.dfSeries_to_Uniquelist(dataframe, 'Ad Server Placement Name') # Ad Server Placement Name


  # Create DF of required fields
    Datafile_Dataframe = dataframe[[
                             #'Delivery Date',
                             'Campaign Name',
                             'Ad Server Placement ID', # = Placement Number in SQL DB
                             'Ad Server Placement Name'
                             ]]
   

    # Create SQL Query to extract PlacementNames and CostMethods
    query_string = 'select Campaign,[Placement/Package Number],PlacementName,PackageType from qa.prisma where Campaign in ( '
    for campaign in CampaignNames:
        if campaign == CampaignNames[-1]: #if last item in list
            query_string += '\n' + "'"+campaign+"')" # close the Sql query with )
        else:
            query_string += '\n' + "'"+campaign+"'," ## append pname to the query search

    # Establish connection to SQL 
    cursor,conn = ConnctToSQL.connect_To_SQL(username,database,server)

    
    # Execute Query and store DF
    SQL_Dataframe = pd.read_sql_query(query_string,conn) 
   

    # Modify column Name to align with SQL 
    Datafile_Dataframe = Datafile_Dataframe.rename(columns={'Ad Server Placement ID': 'Placement/Package Number','Campaign Name': 'Campaign','Ad Server Placement Name':'PlacementName'}) # Turn A to B

    # print(f"Datafile {Datafile_Dataframe.columns.tolist()}")
    # print(f"SQL Database: {SQL_Dataframe.columns.tolist()}")


    ## ================================= Check Palcement/Package Number or Ad Server Placement ID

    # Create a Dataframe where SQL_Dataframe and Datafile_Dataframe differ
    merged_df = pd.merge(Datafile_Dataframe, SQL_Dataframe, on=['Campaign', 'Placement/Package Number'], how='left', indicator=True)

    # Add to index to align with Excel sheet rows
    merged_df.index = merged_df.index + Data_starts

    # Isolate all rows in the Dataframe to mismatching rows
    Composite_Dataframe = merged_df[merged_df['_merge'] == 'left_only'][['Campaign', 'Placement/Package Number']]

    # Display erroneous rows
    if not Composite_Dataframe.empty:
        print(f"\n===============Incorrect AdServerPlacementIDs=============== \n{Composite_Dataframe}")


    ## ================================= Check PalcementName or AD Server Placement Name 

    # Create a Dataframe where SQL_Dataframe and Datafile_Dataframe differ
    merged_df = pd.merge(Datafile_Dataframe, SQL_Dataframe, on=['Campaign', 'PlacementName'], how='left', indicator=True)
   
    # Add to index to align with Excel sheet rows
    merged_df.index = merged_df.index + Data_starts

    # Isolate all rows in the Dataframe to mismatching rows
    Composite_Dataframe = merged_df[merged_df['_merge'] == 'left_only'][['Campaign', 'PlacementName']]

    # Display erroneous rows
    if not Composite_Dataframe.empty:
        print(f"\n===============Incorrect Ad Server PlacementNames=============== \n{Composite_Dataframe}")



    ## ================================= Check Package Types


    # Create a Dataframe where SQL_Dataframe and Datafile_Dataframe differ
    if not SQL_Dataframe.empty:
        print(SQL_Dataframe)







