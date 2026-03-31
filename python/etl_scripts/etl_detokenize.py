import pandas as pd
import os
import sys

# Add the src directory to the Python path to allow importing pii_tokenizer
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from pii_tokenizer import detokenize

# In a real-world scenario, this would be a secure lookup service/database.
# For this demo, we'll use a simple dictionary as a mock "token vault".
TOKEN_VAULT = {
    "TOKEN_NAME_1": "John Doe",
    "TOKEN_EMAIL_1": "john.doe@example.com",
    "TOKEN_NAME_2": "Jane Smith",
    "TOKEN_EMAIL_2": "jane.smith@example.com",
    "TOKEN_NAME_3": "Peter Jones",
    "TOKEN_EMAIL_3": "peter.jones@example.com",
}

def detokenize_value(token: str) -> str:
    """Looks up a token in the vault. Returns original if not found."""
    return TOKEN_VAULT.get(token, token)

def etl_detokenize_pii(file_path: str) -> pd.DataFrame:
    """
    Reads a CSV file with tokenized data, detokenizes PII columns, and returns a DataFrame.
    """
    print(f"--- Running ETL: Detokenize PII from {file_path} ---")
    
    try:
        df = pd.read_csv(file_path)
        print("Original (tokenized) DataFrame head:")
        print(df.head())

        pii_columns = ['name', 'email'] # Columns identified as PII

        for col in pii_columns:
            if col in df.columns:
                print(f"Detokenizing column: '{col}'")
                # Apply the detokenization function to the column
                df[col] = df[col].apply(lambda x: detokenize_value(x) if pd.notna(x) else x)
            else:
                print(f"Warning: PII column '{col}' not found in the file.")

        print("\nDetokenized DataFrame head:")
        print(df.head())
        print(f"--- ETL Detokenize PII complete for {file_path} ---")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred during detokenization ETL: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    # Assuming the script is run from python/etl_scripts/
    current_dir = os.path.dirname(__file__)
    data_file_path = os.path.join(current_dir, '..', 'data', 'data_tokenized.csv')
    
    detokenized_df = etl_detokenize_pii(data_file_path)
    # You can now further process or save the detokenized_df
    # For example: detokenized_df.to_csv('detokenized_output.csv', index=False)
