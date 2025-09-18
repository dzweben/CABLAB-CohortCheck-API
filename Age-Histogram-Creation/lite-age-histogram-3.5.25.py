


#%%
## Create LITe age data frame
import pandas as pd

# Create a new DataFrame called lite_age with columns 'record_id' and 'age'
projectliteage = pd.DataFrame(columns=['record_id', 'age'])

# %%
import pandas as pd

# Function to extract numeric, non-NA values from column A of specific sheets in Google Sheets
def get_record_ids_from_sheets(service, spreadsheet_id, sheet_names):
    record_ids = []
    
    for sheet_name in sheet_names:
        range_name = f"{sheet_name}!A:A"
        result = service.spreadsheets().values().get(spreadsheetId=spreadsheet_id, range=range_name).execute()
        values = result.get('values', [])

        # Extract numeric, non-NA values
        for row in values:
            if row and str(row[0]).isdigit():  # Ensure the value is numeric
                record_ids.append(int(row[0]))

    return record_ids

def main():
    # Authenticate with Google Sheets
    credentials_file = '/Users/dannyzweben/Desktop/CABLAB_Files/STEMA_imports/Google_API/arcane-boulder-445318-e0-ae3efe15a20e.json'
    service = authenticate_google_sheets(credentials_file)
    
    # Define spreadsheet ID
    spreadsheet_id = '18LScSoBcT8XmwA_WjfeN4Lt2PZESDm7FycAqocZ1cH4'
    
    # Define sheet names to extract from
    sheet_names = ["1000", "2000", "3000"]

    # Get record IDs from Google Sheets
    record_ids = get_record_ids_from_sheets(service, spreadsheet_id, sheet_names)

    # Create DataFrame and populate with extracted record IDs
    projectliteage = pd.DataFrame({'record_id': record_ids, 'age': None})  # Placeholder for age column

    print(projectliteage)  # Print to check output
    return projectliteage

if __name__ == "__main__":
    projectliteage = main()  # Call main() and assign returned DataFrame


#%%
### fill in age column from redcap data

import pandas as pd
import requests

# Function to call REDCap API
def call_redcap_api(api_url, api_token, record_id):
    data = {
        'token': api_token,
        'content': 'record',
        'format': 'json',
        'type': 'flat',
        'records': [record_id],
        'fields': ['record_id', 'participant_age'],
        'rawOrLabel': 'raw',
        'rawOrLabelHeaders': 'raw',
        'exportCheckboxLabel': 'false',
        'exportSurveyFields': 'false',
        'exportDataAccessGroups': 'false',
        'returnFormat': 'json'
    }
    response = requests.post(api_url, data=data)
    return response.json()



# Call REDCap API for each record_id to get participant_age
api_url = 'https://cphapps.temple.edu/redcap/api/'
api_token = 'Personal API TOKEN'
ages = []
for record_id in projectliteage['record_id']:
    redcap_data = call_redcap_api(api_url, api_token, record_id)
    if redcap_data and 'participant_age' in redcap_data[0]:
        ages.append(redcap_data[0]['participant_age'])
    else:
        ages.append(None)  # Handle case where age is not found

# Update DataFrame with ages
projectliteage['age'] = ages

print(projectliteage)  # Print to check output
# %%

