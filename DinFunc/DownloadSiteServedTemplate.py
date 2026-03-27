import requests,os,shutil

def downloadSiteServedTemplate():
    url = "https://www.datocms-assets.com/153350/1755673083-wpp-media-all-agencies-siteserveddattemplatelink.xlsx"
    response = requests.get(url,stream=True)
    # print(response.raise_for_status())  # Check for request errors
    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError as err:
        print(f"\n\t*****Error Detected:\n\t\tHTTP error occurred with site: {err}\n")
        quit()
            
    # Extract filename from URL
    filename = url.split("/")[-1]

    # Rename the file to be easily identifiable 
    new_filename = "SiteServed_Template.xlsx"

    # Define the Downloads folder path
    downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
    download_path = os.path.join(downloads_folder, new_filename)
    print(download_path)

    # Get the current working directory and store it in the correct folder [Must be here for other functions to use the file]
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir + '\\SiteservedValidationApp', new_filename) 
    
    # Save the file
    with open(file_path, "wb") as file:
        for chunk in response.iter_content(chunk_size=8192):
            file.write(chunk)

    shutil.copy(file_path,downloads_folder)
    # Message to user
    print(f"\n\n\t***Site Served Template has been saved to the following: \n\t\t-Your current working directory as : {os.path.join(current_dir,new_filename)} \n\t\t-To your downloads as {os.path.join(downloads_folder,new_filename)}\n")

# downloadSiteServedTemplate()