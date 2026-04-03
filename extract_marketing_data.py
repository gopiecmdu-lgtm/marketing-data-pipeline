import json
import os
import pandas as pd
from datetime import datetime

# Define file paths
RAW_DATA_PATH = 'data/raw/source_data.json'
PROCESSED_PATH = 'data/processed/'

def extract_raw_data():
    """Simulates fetching data from a Marketing API."""
    print(f"[{datetime.now()}] Starting extraction...")
    
    try:
        # 1. Check if the raw file exists
        if not os.path.exists(RAW_DATA_PATH):
            raise FileNotFoundError(f"Missing source file at {RAW_DATA_PATH}")

        # 2. Load the JSON data
        with open(RAW_DATA_PATH, 'r') as file:
            raw_data = json.load(file)
        
        # 3. Convert to a DataFrame (Standardizes the format)
        df = pd.DataFrame(raw_data)
        print(f"Successfully extracted {len(df)} rows.")
        
        # 4. Save a 'staged' version to the processed folder
        output_file = os.path.join(PROCESSED_PATH, 'staged_marketing_data.csv')
        df.to_csv(output_file, index=False)
        print(f"Data staged at: {output_file}")
        
        return df

    except Exception as e:
        print(f"ERROR during extraction: {e}")
        return None

if __name__ == "__main__":
    extract_raw_data()
