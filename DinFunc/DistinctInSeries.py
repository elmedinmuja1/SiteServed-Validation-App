

## turn a column in a dataframe to a unique list
def dfSeries_to_Uniquelist(df,column):
    import pandas as pd
    # check if column is in the dataframe
    headers = df.columns
    if column not in headers.tolist():
        return f"Column {column} not found in the file. Please review"
    
    unique_items = df[column].unique().tolist() # list of unique attributes SQL

    return unique_items