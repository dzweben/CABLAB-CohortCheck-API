import requests
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

# REDCap API endpoint and API key
API_URL = "https://cphapps.temple.edu/redcap/api/"
API_KEY = "Personal API TOKEN"

# Path to the input and output CSV files
input_csv_path = "/Users/dannyzweben/Desktop/CABLAB_Files/AGE-Cohort-Check/age.check.csv"
output_csv_path = "/Users/dannyzweben/Desktop/CABLAB_Files/AGE-Cohort-Check/age.check_updated.csv"

# Read the input CSV file
df = pd.read_csv(input_csv_path)

# Ensure the required columns exist
if "Record_ID" not in df.columns or "Age" not in df.columns:
    raise ValueError("The input CSV must have 'Record_ID' and 'Age' columns.")

# Function to fetch participant_age for a specific record_id
def fetch_participant_age(record_id):
    payload = {
        "token": API_KEY,
        "content": "record",
        "format": "json",
        "records[0]": record_id,  # Specify the record_id
        "fields[0]": "participant_age",  # Specify the field to fetch
        "events[0]": "preenrollment_arm_1"  # Specify the event
    }
    try:
        response = requests.post(API_URL, data=payload)
        if response.status_code != 200:
            print(f"Failed to fetch participant_age for record {record_id}: {response.text}")
            return record_id, None

        response_data = response.json()
        if response_data and "participant_age" in response_data[0]:
            return record_id, response_data[0]["participant_age"]
        else:
            return record_id, None
    except Exception as e:
        print(f"Error fetching age for record {record_id}: {e}")
        return record_id, None

# Prepare a list of valid Record_IDs
valid_record_ids = df["Record_ID"].dropna().astype(int).astype(str).tolist()

# Fetch ages concurrently using ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=10) as executor:  # Adjust max_workers based on your system
    results = list(executor.map(fetch_participant_age, valid_record_ids))

# Update the DataFrame with fetched ages
for record_id, age in results:
    df.loc[df["Record_ID"] == float(record_id), "Age"] = age
    print(f"Updated Record_ID {record_id} with Age: {age}")

# Save the updated DataFrame to a new CSV file
df.to_csv(output_csv_path, index=False)

print(f"Updated CSV saved to {output_csv_path}")

