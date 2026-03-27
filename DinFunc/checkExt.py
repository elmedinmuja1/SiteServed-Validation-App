import os,sys

'''

Can use             if any(filepath.endswith(ext) for ext in valid_file_extensions):

'''

# Check that file Extension is one of the valid file types; e.g ['.xlsx','xls.','.csv']
def checkExt(filename,list_of_extensions):
    import os,sys
    file_extension = os.path.splitext(filename)[1]

    if file_extension.lower() not in list_of_extensions:
        return False
    else: 
        True 



# FP = r'C:/Users/Elmedin.Muja/OneDrive - insidemedia.net/Desktop/0workFunctions/String generator/Sample Codebook.xlsx'
# checkExt(FP,['.xlsx','xls','csv'])