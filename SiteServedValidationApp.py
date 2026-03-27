import os,json,re,webbrowser,requests
import pandas as pd
from tkinter import filedialog
import tkinter as tk
from DinFunc import (VerifyHeaders,CheckTabName,checkExt,JsonToList,
                     VerifyVideoMetrics,VerifyDeliveryMetrics,
                     VerifyCustomActions,RenameFile,CopyToBlank,CleanUp,
                     VerifyCostMethods,CheckPlacementNames,DeleteRows,DownloadSiteServedTemplate)

global checkbox_values

# ============================== SETTINGS

# Load Headers JSON
Headers_json_fp = os.path.join(os.getcwd(), 'SSheaders.json') ## filepath to headers json
SiteServed_Columns = JsonToList.JsonToList(Headers_json_fp) # headers

## Load Settings JSON
with open('settings.json','r') as file:
    settings = json.load(file)

Tabname = settings["SiteServedSettings"]["Tab_Name"] # Required Tabname
Valid_File_Extension = settings["SiteServedSettings"]["Valid_File_Extensions"] # Valid File Extensions
SkipRows = settings["SiteServedSettings"]["skiprows"] # Data starts at row 16, Headers at 15
Start_Column = settings["SiteServedSettings"]["Start_Column"] # Data starts in column B
End_Column = settings["SiteServedSettings"]["End_Column"] # Data ends at Column AE
special_characters = settings["SiteServedSettings"]["Special_characters"] 


# ============================== SETTINGS

# File checks; Fail = cannot continue

# Function to select file from dialog box; run file checks
def select_file():

    # Open file dialog and get the selected file path
    file_path = filedialog.askopenfilename()  
    if file_path:  # Check if a file was selected
        file_path_entry.delete(0, tk.END)  # Clear the entry box
        file_path_entry.insert(0, file_path)  # Insert the file path into the entry box

# Placeholder for message box
        message = ''    # Determine message to display; Disable/Enable Submit Button

    # Verify extension
        if not any(file_path.endswith(ext) for ext in Valid_File_Extension):
            message += f"Invalid File type submitted. Please submit one of the following:{Valid_File_Extension}\n" # Populate message 
            submit_button.config(state=tk.DISABLED)  # Disable submit button
        else:

        # Check for an Special Characters in filename
            if bool(re.search(special_characters, file_path)):
                print(f"Special characters: {re.search(special_characters,file_path)}")
                message += f"Filename contains special characters {special_characters}, please remove before upload\n" # Populate message  
                submit_button.config(state=tk.DISABLED)  # Disable submit button

        # Check tab name
            if not CheckTabName.check_tab_exists(file_path):
                print(f"Tabname status: {CheckTabName.check_tab_exists(file_path)}")
                message += 'Tab name is incorrect. Please provide a file with valid tab name "Site Served"\n' # Populate message 
                submit_button.config(state=tk.DISABLED)  # Disable submit button

        # Check headers
            if not VerifyHeaders.VerifyHeaders(file_path):
                print(VerifyHeaders.VerifyHeaders(file_path))
                message = 'File Headers are incorrect. \n' # Populate message 

        # Load error
        if message:
            submit_button.config(state=tk.DISABLED)
        else:
            submit_button.config(state=tk.NORMAL)
        feedback_label.config(text=message,fg='red',font=("Times New Roman",12,"bold")) # Display Message

    

# Callback function for the 'Delete rows' checkbox
def toggle_row_indexes():
    if checkbox_var11.get() == 1:  # Checkbox is checked
        # Display the row indexes Entry box
        row_index_label.pack(side="left", padx=5)
        row_index_entry.pack(side="left", padx=5)
    else:  # Checkbox is unchecked
        # Hide the row indexes Entry box
        row_index_label.pack_forget()
        row_index_entry.pack_forget()

# Uncheck all checkbox widgets
def uncheck_all():
    """Set all checkboxes to an unchecked state."""
    # checkbox_var1.set(0)
    # checkbox_var2.set(0) # removed
    checkbox_var3.set(0)
    checkbox_var4.set(0)
    checkbox_var5.set(0)
    checkbox_var6.set(0)
    checkbox_var7.set(0)
    checkbox_var8.set(0)
    checkbox_var9.set(0)
    checkbox_var10.set(0)
    checkbox_var11.set(0)
    for checkbox_widget in checkbox_values:
        print(checkbox_widget)


# store binary value in dict of checkbox status
def Submit():
    # global checkbox_values
    # Store the values of the checkboxes in a dictionary
    checkbox_values = {
        #"Validate Headers": checkbox_var1.get(),
         #"Validate TabName": checkbox_var2.get(),
          "Validate Video Metrics": checkbox_var3.get(),
           "Validate Delivery Metrics": checkbox_var4.get(),
            "Validate Custom Actions Metrics": checkbox_var5.get(),
             "Clean Up": checkbox_var6.get(),
              "Rename File": checkbox_var7.get(),
               "Copy to Blank Template":checkbox_var8.get(),
                "Verify Cost Methods":checkbox_var9.get(),
                 "Verify Placement Names":checkbox_var10.get(),
                  "Delete Rows":checkbox_var11.get()
    }
    
    print(file_path_entry.get())

    # Create the Data Frame
    df = pd.read_excel(file_path_entry.get(),
            skiprows= SkipRows,             # starts at the headers level
             usecols=range(Start_Column,End_Column),                    # 0 = A
              engine='openpyxl',      
               sheet_name=Tabname)  
    
    # # Tests
    # print('\n'.join(f"{k}: {v}" for k, v in checkbox_values.items() if v == 1),'\n')
    # print(f"Delivery Date Column index is 1?: {df.columns.get_loc('Delivery Date') == 1}")
    # print(f"CampaignID Column index is 34?: {df.columns.get_loc('CampaignID') == 40}")

    

# Execute function based dictionary binary, 1 = execute 
    
    # # Validate Headers
    # if checkbox_values.get("Validate Headers") == 1 :
    #     VerifyHeaders.VerifyHeaders(df)

    # # Verify Video Metrics meet requirements
    # if checkbox_values.get("Validate Video Metrics") == 1:
    #     VerifyVideoMetrics.VerifyVideoMetrics(df)

    # # Verify Delivery Metrics meet requirements
    # if checkbox_values.get("Validate Delivery Metrics") == 1:
    #     VerifyDeliveryMetrics.VerifyDeliveryMetrics(df)

    # # Verify Custom Actions requirements 
    # if checkbox_values.get("Validate Custom Actions Metrics") == 1:
    #     VerifyCustomActions.VerifyCustomActionsMetrics(df)

    # # Clean up; remove blanks, remove lines with no metrics
    # if checkbox_values.get("Clean up") == 1:
    #     CleanUp.cleanUp(file_path_entry.get())

    # # Rename files with metric details
    # if checkbox_values.get("Rename File") == 1:
    #     try:
    #         RenameFile.rename_with_details(df,file_path_entry.get())
    #     except PermissionError: # Error results from open file
    #         pass

    # # Transfer data to a blank Template 
    # if checkbox_values.get('Copy to Blank Template') == 1:
    #     CopyToBlank.CopyToBlankSSTemplate(file_path_entry.get())

    # # Cost Method Check
    # if checkbox_values.get('Verify Cost Methods') == 1:
    #     VerifyCostMethods.CostmethodVerification(file_path_entry.get())

    # # Placement Check; not working?
    # if checkbox_values.get('Verify Placement Names') == 1:
    #     CheckPlacementNames.VerifyPlacementName_IDs(file_path_entry.get())

    # # Given a list of index, delete those rows; CustomRowDelete
    # if checkbox_values.get('Delete Rows') == 1:
    #     DeleteRows.Deleterows(file_path_entry.get(),row_index_entry.get())


# # Option 2, dynamic function execution 
    
    # Mapping of dictionary keys to functions 
    key_to_function = { 
                    # Name of checkbox: Function, <arguments>
        # "Validate Headers": (VerifyHeaders.VerifyHeaders, df),
        "Validate Video Metrics": (VerifyVideoMetrics.VerifyVideoMetrics, df),
        "Validate Delivery Metrics": (VerifyDeliveryMetrics.VerifyDeliveryMetrics, df),
        "Validate Custom Actions Metrics": (VerifyCustomActions.VerifyCustomActionsMetrics,df),
        "Clean Up": (CleanUp.cleanUp, file_path_entry.get()),
        "Rename File": (RenameFile.rename_with_details, df,file_path_entry.get()),
        "Copy to Blank Template": (CopyToBlank.CopyToBlankSSTemplate, file_path_entry.get()),
        "Verify Cost Methods": (VerifyCostMethods.CostmethodVerification, file_path_entry.get()),
        "Verify Placement Names": (CheckPlacementNames.VerifyPlacementName_IDs, file_path_entry.get()),
        "Delete Rows":(file_path_entry.get())
    }


    for key, value in checkbox_values.items():
        if value == 1:
            func_tuple = key_to_function.get(key)
            if func_tuple:
                func = func_tuple[0]       # first element is always the function
                args = func_tuple[1:]      # the rest are arguments
                func(*args)                # unpack arguments when calling
            else:
                print(f"No function mapped for key: {key}")
                

    return checkbox_values

# # Function to display tooltip
# def show_tooltip(event, tooltip_text):
#     tooltip_label.config(text=tooltip_text)
#     tooltip_label.place(x=event.x_root - root.winfo_rootx() + 10, y=event.y_root - root.winfo_rooty() + 20)

# # Function to hide tooltip
# def hide_tooltip(event):
#     tooltip_label.place_forget()



# Initialize the main window
root = tk.Tk()
root.title("File Selector")

# Entry box to display file path
file_path_entry = tk.Entry(root, width=50)
file_path_entry.pack(side="left", anchor='w')

# Button to open file explorer
select_button = tk.Button(root, text="Select File", command=select_file)
select_button.pack(side="left", anchor='w')

# Create an initially empty label to display a message
feedback_label = tk.Label(root, text="")
feedback_label.pack(anchor='w')

# Button to retrieve and print checkbox values
submit_button = tk.Button(root, text="Submit", command=Submit) # Default State is Disabled
submit_button.pack(side='bottom',anchor='w')

# Site to download Site Served Template
open_button = tk.Button(root, text="Download template", command=DownloadSiteServedTemplate.downloadSiteServedTemplate)
open_button.pack(side='bottom',anchor='w')


# Section for row indexes (initially hidden/Delete Rows)
row_index_label = tk.Label(root, text="Insert row indexes:")
row_index_entry = tk.Entry(root, width=30)


# Set Datatype for Checkboxes; 1/0
checkbox_var1 = tk.IntVar()
checkbox_var2 = tk.IntVar()
checkbox_var3 = tk.IntVar()
checkbox_var4 = tk.IntVar()
checkbox_var5 = tk.IntVar()
checkbox_var6 = tk.IntVar()
checkbox_var7 = tk.IntVar()
checkbox_var8 = tk.IntVar()
checkbox_var9 = tk.IntVar()
checkbox_var10 = tk.IntVar()
checkbox_var11 = tk.IntVar()


# Tooltips
# # Create an info icon as a Label widget
# info_icon1 = tk.Label(root, text="ℹ️", font=("Arial", 10, "bold"), fg="blue", cursor="hand2")
# info_icon1.pack(anchor='w', side="right")
# # Add tooltip functionality for the info icon
# tooltip_label = tk.Label(root, text="", bg="yellow", font=("Arial", 10), wraplength=200)
# info_icon1.bind("<Enter>", lambda e: show_tooltip(e, "Checks if the headers in the file match the required structure."))
# info_icon1.bind("<Leave>", hide_tooltip)



# # Add checkboxes and position
# checkbox1 = tk.Checkbutton(root, text="Validate Headers", variable=checkbox_var1)
# checkbox1.pack(anchor='w')

# checkbox2 = tk.Checkbutton(root, text="Validate TabName*", variable=checkbox_var2)
# checkbox2.pack(anchor='w')

checkbox3 = tk.Checkbutton(root, text="Validate Video Metrics", variable=checkbox_var3)
checkbox3.pack(anchor='w')

checkbox4 = tk.Checkbutton(root, text="Validate Delivery Metrics", variable=checkbox_var4)
checkbox4.pack(anchor='w')

checkbox5 = tk.Checkbutton(root, text="Validate Custom Actions Metrics", variable=checkbox_var5)
checkbox5.pack(anchor='w')

checkbox6 = tk.Checkbutton(root, text="Clean up", variable=checkbox_var6)
checkbox6.pack(anchor='w')

checkbox7 = tk.Checkbutton(root, text="Rename File", variable=checkbox_var7)
checkbox7.pack(anchor='w')

checkbox8 = tk.Checkbutton(root, text="Copy to Blank Template", variable=checkbox_var8)
checkbox8.pack(anchor='w')

checkbox9 = tk.Checkbutton(root, text="Verify Cost Methods [Requires SQL Access]", variable=checkbox_var9)
checkbox9.pack(anchor='w')

checkbox10 = tk.Checkbutton(root, text="Verify Placement Names and IDs [Requires SQL Access]", variable=checkbox_var10)
checkbox10.pack(anchor='w')

checkbox11 = tk.Checkbutton(root, text="Delete Rows", variable=checkbox_var11,command=toggle_row_indexes)
checkbox11.pack(anchor='w')

# Button to uncheck all checkboxes
uncheck_button = tk.Button(root, text="Uncheck All", command=uncheck_all)
uncheck_button.pack(pady=10)

# Run the application
root.mainloop()



