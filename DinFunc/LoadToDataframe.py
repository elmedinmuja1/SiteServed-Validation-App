import pandas as pd,os
from pathlib import Path


# Load to DataFrame 
def Load_to_dataframe(filepath):
    ext = os.path.splitext(filepath)[1].lower()

    if ext == '.csv':
        df = pd.read_csv(filepath)
    elif ext in ['.xlsx','.xls','xls','xlsx']:
        df = pd.read_excel(filepath)
    else:
        return ValueError('Unsupport filetype')
    
    # Get the path to the user's home directory
    home_directory = Path.home()

    # Construct the full path to the Downloads folder
    downloads_folder = home_directory / 'Downloads' 

    # Define the file name
    filename = 'my_data.csv'

    # Combine the Downloads folder path and filename
    full_path = downloads_folder / filename

    # Save the DataFrame to a CSV file in the Downloads folder
    df.to_csv(full_path, index=False) 
    print(f"\nFile has been saved to: \n\t{full_path}\n")


fp = r'C:\Users\Elmedin.Muja\Downloads\7.15.25 DataTransfer Digital repull.csv'
Load_to_dataframe(fp)