import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import PatternFill

# Path to the input and output files
input_csv_path = "/Users/dannyzweben/Desktop/CABLAB_Files/AGE-Cohort-Check/age.check_updated.csv"
output_excel_path = "/Users/dannyzweben/Desktop/CABLAB_Files/AGE-Cohort-Check/age.check_highlighted.xlsx"

# Read the CSV file
df = pd.read_csv(input_csv_path)

# Ensure the required columns exist
if "PID" not in df.columns or "Age" not in df.columns:
    raise ValueError("The input CSV must have 'PID' and 'Age' columns.")

# Function to check PID and Age and set the pid_check value
def check_pid(pid, age):
    try:
        pid_str = str(int(float(pid)))  # Ensure PID is treated as a string
    except ValueError:
        return "No Highlight"

    if pid_str.startswith("1"):
        if 6 <= age <= 12:
            return "Green"
        else:
            return "Red"
    elif pid_str.startswith("2"):
        if 13 <= age <= 17:
            return "Green"
        else:
            return "Red"
    elif pid_str.startswith("3"):
        if age >= 18:
            return "Green"
        else:
            return "Red"
    return "No Highlight"

# Apply the function to create the pid_check column
df["pid_check"] = df.apply(
    lambda row: check_pid(row["PID"], row["Age"]) if not pd.isna(row["PID"]) and not pd.isna(row["Age"]) else "No Highlight",
    axis=1,
)

# Create a new workbook and worksheet
wb = Workbook()
ws = wb.active
ws.title = "Highlighted Data"

# Write the headers
headers = df.columns.tolist()
ws.append(headers)

# Define cell colors
green_fill = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")  # Green
red_fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")    # Red

# Write the data and apply highlights
for index, row in df.iterrows():
    row_data = row.tolist()
    ws.append(row_data)

    # Apply highlighting to the pid_check column based on its value
    pid_check_value = row["pid_check"]
    pid_check_cell = ws.cell(row=index + 2, column=headers.index("pid_check") + 1)  # pid_check column cell
    if pid_check_value == "Green":
        pid_check_cell.fill = green_fill
    elif pid_check_value == "Red":
        pid_check_cell.fill = red_fill

    # Clear the text in the pid_check cell
    pid_check_cell.value = None

# Save the highlighted Excel file
wb.save(output_excel_path)

print(f"Highlighted Excel file saved to {output_excel_path}")
