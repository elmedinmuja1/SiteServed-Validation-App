

## load json data to a varaible for use
def JsonToList(Json_FilePath):


    import json
    import os

    # Given a file path;
    # Open and load the JSON file
    with open(Json_FilePath, 'r') as file:
        data = json.load(file)

    # Now, `data` is a Python list and can be iterated over
    # print("Data loaded from JSON:", data['SSCustomActions'][1])

    return data
