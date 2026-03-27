import os
import pandas
import openpyxl
import pandas as pd
import tkinter as tk
from tkinter import filedialog
import pathlib
import timeit
from openpyxl.utils.cell import *
import os
import tkinter as tk
from tkinter import filedialog
import csv




## compare item indexs and items in list; returns T/F
def compare_lists(list1,list2):
    # combines both lists into one, creates pairings 
    zipit = zip(list1,list2)

    ## store flag items not the same between both lists
    flagList = []

    for item1, item2 in list(zipit):
        if item1 != item2:
            flagList.append(item1)
         

    if len(flagList) == 0:
        return True, flagList
    else:
        return False, flagList


# list1 = ['a','b','c','d','e']
# list2 = ['aa','b','c','d','ee']

# aa,bb = compare_lists(list1,list2)
# print(bb)

############################################################################################################################################


## turn a column in a dataframe to a unique list

def dfSeries_to_Uniquelist(df,column):
    import pandas as pd
    # check if column is in the dataframe
    headers = df.columns
    if column not in headers.tolist():
        return f"Column {column} not found in the file. Please review"
    
    unique_items = df[column].unique().tolist() # list of unique attributes SQL

    return unique_items


# fp = r'C:\Users\Elmedin.Muja\OneDrive - insidemedia.net\Desktop\0workFunctions\New_Work_Functions\Functions\sample_file.xlsx'# FROM OUR SQL
# df = pd.read_excel(fp,engine='openpyxl') # SQL

# aa = dfSeries_to_Uniquelist(df,'attribute name')
# print(aa)

def GiveMeFilePath(Display_Text):
    import tkinter as tk
    import os
    from tkinter import filedialog

    # open window prompts to get file path
    root = tk.Tk()
    root.withdraw()

    
    # datafile
    print(Display_Text)
    filepath = filedialog.askopenfilename()
    
    filename = os.path.basename(filepath) ## filename only
    directory = os.path.dirname(filepath) ## directory w/o filename
    
    # return strings; full path, filename and directory
    return filepath,filename,directory


# fp,fn,dir = GiveMeFilePath()
# print(fp,'\n',fn,'\n',dir,'\n')


def write_to_txtfile(txtfile,string):
    with open(txtfile,'w') as file:
        file.write(string)

        

def convert_xlsx_to_csv(xlsx_filepath):
    import csv
    wb = openpyxl.load_workbook(xlsx_filepath)
    sh = wb['Site Served']
    f = open('example.csv', 'w')

    c = csv.writer(f)
    for r in sh.rows:
        c.writerow([cell.value for cell in r])


def convert_xlsx_to_readableDF(xlsx_filepath):
    xls = pd.ExcelFile(fp, engine='openpyxl')
    df = pd.read_excel(xls)
    return df



# Opens File Explorer to certain folder
def OpenFileLocation(filepath):
    pass
    import os,sys
    os.startfile(filepath)


## load json data to a varaible for use
def json_to_list(Json_FilePath):
    import json
    import os

    # Given a file path;
    # Open and load the JSON file
    with open(Json_FilePath, 'r') as file:
        data = json.load(file)

    # Now, `data` is a Python list and can be iterated over
    # print("Data loaded from JSON:", data['SSCustomActions'][1])

    return data




## connect to sql with given info

def connectoSQL():
    import pyodbc
    import pandas as pd
    sql_client = 'ODBC Driver 17 for SQL Server'

    # email to login
    username = 'elmedin.muja@mindshareworld.com'
    # pw = 'PR<6TmLk'
    # client_name = 'Blackrock'

    print(f"\n**a new window will open up to login to sql".upper())

    ## connection to the SQL Database
    conn = pyodbc.connect('Driver={' + sql_client + '};'
                        
                                                ## baseline: ms-na-prod-sql-baseline.database.windows.net; 
                                                ## Normal DB: ms-na-prod-sql.database.windows.net
                                                    'Server=ms-na-prod-sql.database.windows.net;'

                                                ## blackrock Database: mindshare_us_blackrock; 
                                                ## PROD DB: MSNA-PRD-Intelligent-Data
                                                    'Database=MSNA-PRD-Intelligent-Data;'
                                                    'Encrypt=yes;'
                                                    'TrustServerCertificate=yes;'
    ##                              'PWD=' + pw + ';'
    ##                              'Trusted_Connection=yes;'
                                                    'Authentication=ActiveDirectoryInteractive;'
                                                    'UID=' + username + ';'
                            )


    # create cursor object
    cursor = conn.cursor()

    return cursor,conn


# sample of how to run the sql connection
'''
cursor,conn = connectoSQL()
search_query = 'select * from t_client'
df = pd.read_sql_query(search_query,conn)
print(df)
'''


