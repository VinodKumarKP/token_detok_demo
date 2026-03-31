import pandas as pd
import os
import sys

def etl_load_no_pii(file_path: str) -> pd.DataFrame:
    """
    Reads a CSV file that does not contain PII and loads it into a DataFrame.
    """
    print(f"--- Running ETL: Load No PII Data from {file_path} ---")
    
    try:
        df = pd.read_csv(file_path)
        print("Loaded DataFrame head (no PII):")
        print(df.head())
        print(f"--- ETL Load No PII Data complete for {file_path} ---")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred during loading no PII data ETL: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    # Assuming the script is run from python/etl_scripts/
    current_dir = os.path.dirname(__file__)
    data_file_path = os.path.join(current_dir, '..', 'data', 'data_no_pii.csv')
    
    no_pii_df = etl_load_no_pii(data_file_path)
    # You can now further process or save the no_pii_df
    # For example: no_pii_df.to_csv('no_pii_output.csv', index=False)
