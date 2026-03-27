import pandas as pd
from DinFunc import DistinctInSeries
from DinFunc import ConnctToSQL
import json

# ====================================== SETTINGS
Client = '' # add to SQL Query
username = 'elmedin.muja@mindshareworld.com'
server = 'ms-na-prod-sql.database.windows.net' 
database = 'MSNA-PRD-Intelligent-Data'

# Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

TabName = settings["SiteServedSettings"]["Tab_Name"]
Skip_rows= settings["SiteServedSettings"]["skiprows"]
Start_column = settings["SiteServedSettings"]["Start_Column"]
Max_column = settings["SiteServedSettings"]["End_Column"]

def CostmethodVerification(Datafile_Path):

    # Load dataframe 
    dataframe = pd.read_excel(Datafile_Path,
                skiprows= Skip_rows,             # starts at the headers level
                usecols=range(Start_column,Max_column),                    # 0 = A
                engine='openpyxl',      
                sheet_name=TabName) 


    # Create DF of PlacementNames and Cost Methods [from Datafile]
    Datafile_Df = dataframe[['Delivery Date','Ad Server Placement Name', 'Cost Method']]

    # Unique list of PlacementNames from Datafile
    placementnames = DistinctInSeries.dfSeries_to_Uniquelist(dataframe,'Ad Server Placement Name')
    # print(placementnames)

    # Create SQL Query to extract PlacementNames and CostMethods
    query_string = 'select PlacementName,CostMethod from qa.prisma where Client like '+"'%"+Client+"%'"+' and PlacementName in ( '
    for pnames in placementnames:
        if pnames == placementnames[-1]: #if last item in list
            query_string += '\n' + "'"+pnames+"')" # close the Sql query with )
        else:
            query_string += '\n' + "'"+pnames+"'," ## append pname to the query search
    # print('\n\t',query_string)

    # Establish connection to SQL 
    cursor,conn = ConnctToSQL.connect_To_SQL(username,database,server)

    # Execute Query and store DF
    SQLdf = pd.read_sql_query(query_string,conn) 
    
    # Create a Dictionary; key = PlacementName value = CostMethod 
    SQL_Dict = SQLdf.set_index('PlacementName')['CostMethod'].to_dict() # create a dict for Pname = CM [SQL]

    # Function to check each row
    def check_matches(row):
        key = row['Ad Server Placement Name']
        value = row['Cost Method']
        # Check if key exists in sqlDict and if values match
        return SQL_Dict.get(key) == value

    # apply check_matches, append False for incorrect
    Datafile_Df['Matches'] = Datafile_Df.apply(check_matches, axis=1)


    ## add the column for correct values
    Datafile_Df['Correct Cost Method'] = dataframe['Ad Server Placement Name'].map(SQL_Dict)

    # Show the values 
    print(f"The following rows have incorrect Cost Method Values")
    print(Datafile_Df[Datafile_Df['Matches'] == False])
