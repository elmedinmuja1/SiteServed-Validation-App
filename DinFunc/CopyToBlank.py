import openpyxl, os, json, shutil,datetime,timeit,openpyxl
import pathlib  as path
import tkinter as tk
from tkinter import filedialog


# Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

Required_tab_name = settings["SiteServedSettings"]["Tab_Name"]



def CopyToBlankSSTemplate(filepath):

    # Create new folder to store new file
    StoredFiles_Folder = os.path.dirname(filepath) + '\\CopiedFiles' # folder path

    # If folder doesnt exit, create it
    if os.path.exists(StoredFiles_Folder) != True:
        # create folder 
        os.mkdir(StoredFiles_Folder) 


    # Create workbook and worksheet objects
    DataFile_wb = openpyxl.load_workbook(filepath)
    DataFile_ws = DataFile_wb[Required_tab_name]

    BlankTemplate = 'Site Served Template.xlsx'
    Blank_Template_wb = openpyxl.load_workbook(BlankTemplate) # wb

    sheet_names = Blank_Template_wb.sheetnames
    blankSS_ws = Blank_Template_wb[Required_tab_name] #ws


    # Max Row
    max_row = max((b.row for b in DataFile_ws['B'] if b.value is not None))


    # While looping through row and col, paste data
    for col in range(2,46): # loop through columns
        for row in range(16,max_row+1): # within each column, loop through rows
            coordinate = DataFile_ws.cell(row=row,column=col).coordinate # cell coordinate
            value = DataFile_ws.cell(row=row,column=col).value # cell value

            # for each cooresponding cell, paste th value
            blankSS_ws[coordinate] = value

    newfileSave = StoredFiles_Folder + '\\[COPIED]' + os.path.basename(filepath)
    print(f"File Successfully Copied. You can find it here:\n{newfileSave}")
    ## save the file as [COPIED] + filename in the directory with    the datafile
    Blank_Template_wb.save(newfileSave)
    Blank_Template_wb.close()


    # open the file explorer 


    