# Age Cohort Data Integration – How It Works

This script automates the process of retrieving and analyzing participant age data by integrating **Google Sheets API** and **REDCap API**. The final step visualizes the age distribution using a histogram.

---

## **1. Authenticate APIs**
- Connects to **Google Sheets API** using a service account JSON key.
- Calls **REDCap API** using a project-specific API token.

## **2. Extract Record IDs from Google Sheets**
- Pulls **record IDs** from specific Google Sheets (e.g., "1000", "2000", "3000").
- Ensures only numeric, non-empty values are collected.
- Stores the extracted IDs in a Pandas **DataFrame** (`projectliteage`).

## **3. Retrieve Age Data from REDCap**
- For each `record_id`, it requests **participant age** from REDCap.
- If an age is found, it’s added to the DataFrame; otherwise, it's left as `None`.

## **4. Generate an Age Histogram**
- Once the DataFrame is populated, it creates a **histogram** of participant ages.
- The x-axis is structured to display ages in order without skipping values.
- The histogram provides a **visual representation of the age distribution** in the dataset.

## **5. Final Output**
- The resulting DataFrame contains `record_id` and `age` columns.
- The histogram helps in analyzing **age cohort distributions**.

This workflow automates data extraction, merges participant information from multiple sources, and provides a visual summary of the age data for further analysis.
