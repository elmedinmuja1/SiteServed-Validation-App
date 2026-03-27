import pyodbc
import pandas as pd

# Establish a cursor object to SQL
def connect_To_SQL(username,database,server):


    # Drivers for our Server
    sql_client = 'ODBC Driver 17 for SQL Server'

    # email to login
    # pw = 'PR<6TmLk'
    # client_name = 'Blackrock'

    print(f"\n**a new window will open up to login to sql".upper())

    ## connection to the SQL Database
    conn = pyodbc.connect('Driver={' + sql_client + '};'
                        
                                                ## Baseline: ms-na-prod-sql-baseline.database.windows.net; 
                                                ## General DB: ms-na-prod-sql.database.windows.net
                                                    'Server=' + server + ';'

                                                ## Blackrock Database: mindshare_us_blackrock; 
                                                ## Production DB: MSNA-PRD-Intelligent-Data
                                                    'Database=' + database + ';'
                                                    'Encrypt=yes;'
                                                    'TrustServerCertificate=yes;'
    ##                                             'PWD=' + pw + ';'
    ##                                             'Trusted_Connection=yes;'
                                                    'Authentication=ActiveDirectoryInteractive;'
                                                    'UID=' + username + ';'
                            )


    # Set Cursor object
    cursor = conn.cursor()

    return cursor,conn