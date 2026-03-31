import pandas as pd
import os
import sys

# Add the src directory to the Python path to allow importing pii_tokenizer
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from pii_tokenizer import tokenize

def etl_tokenize_pii(file_path: str) -> pd.DataFrame:
    """
    Reads a CSV file, tokenizes specified PII columns, and returns a DataFrame.
    """
    print(f"--- Running ETL: Tokenize PII from {file_path} ---")
    
    try:
        df = pd.read_csv(file_path)
        print("Original DataFrame head:")
        print(df.head())

        pii_columns = ['name', 'email'] # Columns identified as PII

        for col in pii_columns:
            if col in df.columns:
                print(f"Tokenizing column: '{col}'")
                # In a real scenario, you'd integrate with a PII tokenization service
                # For this demo, we'll simulate tokenization by hashing the value
                # and prefixing it, or using the simple word tokenizer for general text.
                if col == 'name':
                    df[col] = df[col].apply(lambda x: f"TOKEN_NAME_{hash(x)}" if pd.notna(x) else x)
                elif col == 'email':
                    df[col] = df[col].apply(lambda x: f"TOKEN_EMAIL_{hash(x)}" if pd.notna(x) else x)
                else:
                    # Fallback to word tokenization if it's a text field but not specific PII
                    df[col] = df[col].apply(lambda x: ' '.join(tokenize(x)) if pd.notna(x) else x)
            else:
                print(f"Warning: PII column '{col}' not found in the file.")

        print("\nTokenized DataFrame head:")
        print(df.head())
        print(f"--- ETL Tokenize PII complete for {file_path} ---")
        return df
    except FileNotFoundError:
        print(f"Error: File not found at {file_path}")
        return pd.DataFrame()
    except Exception as e:
        print(f"An error occurred during tokenization ETL: {e}")
        return pd.DataFrame()

if __name__ == "__main__":
    # Assuming the script is run from python/etl_scripts/
    current_dir = os.path.dirname(__file__)
    data_file_path = os.path.join(current_dir, '..', 'data', 'data_with_pii.csv')
    
    tokenized_df = etl_tokenize_pii(data_file_path)
    # You can now further process or save the tokenized_df
    # For example: tokenized_df.to_csv('tokenized_output.csv', index=False)
