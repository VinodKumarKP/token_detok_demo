# python/main.py

import sys
import os

# Add the src directory to the Python path to allow importing pii_tokenizer
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from pii_tokenizer import tokenize, detokenize

def run_demo():
    """
    Demonstrates the usage of the PII tokenizer and detokenizer.
    """
    print("--- PII Tokenization and Detokenization Demo ---")

    sample_data = {
        "record_id": "12345",
        "name": "Alice Wonderland",
        "email": "alice.w@example.com",
        "address": "123 Rabbit Hole, Fantasyland",
        "notes": "This is a sample note with some general information."
    }

    print("\nOriginal Data:")
    for key, value in sample_data.items():
        print(f"  {key}: {value}")

    # Simulate tokenization of PII fields
    tokenized_data = sample_data.copy()
    
    # In a real ETL, you'd identify PII fields and apply tokenization
    # For this demo, let's assume 'name', 'email', 'address' are PII.
    print("\nTokenizing PII fields...")
    if "name" in tokenized_data:
        tokenized_data["name"] = "TOKEN_NAME_" + str(hash(tokenized_data["name"]))
    if "email" in tokenized_data:
        tokenized_data["email"] = "TOKEN_EMAIL_" + str(hash(tokenized_data["email"]))
    if "address" in tokenized_data:
        tokenized_data["address"] = "TOKEN_ADDRESS_" + str(hash(tokenized_data["address"]))
    
    # For the 'notes' field, we'll use our simple word tokenizer
    if "notes" in tokenized_data:
        tokenized_data["notes"] = tokenize(tokenized_data["notes"])

    print("\nData after PII Tokenization (simulated) and general tokenization:")
    for key, value in tokenized_data.items():
        print(f"  {key}: {value}")

    # Simulate detokenization of PII fields and general text
    detokenized_data = tokenized_data.copy()

    print("\nDetokenizing PII fields and general text...")
    # In a real ETL, you'd call a detokenization service for PII tokens
    # For this demo, we'll just revert the simulated tokens.
    # This part would typically involve looking up the original values from a secure store.
    if "name" in detokenized_data and detokenized_data["name"].startswith("TOKEN_NAME_"):
        # This is a placeholder. In reality, you'd retrieve the original name.
        detokenized_data["name"] = "Alice Wonderland" # Placeholder for actual detokenization
    if "email" in detokenized_data and detokenized_data["email"].startswith("TOKEN_EMAIL_"):
        detokenized_data["email"] = "alice.w@example.com" # Placeholder
    if "address" in detokenized_data and detokenized_data["address"].startswith("TOKEN_ADDRESS_"):
        detokenized_data["address"] = "123 Rabbit Hole, Fantasyland" # Placeholder

    if "notes" in detokenized_data and isinstance(detokenized_data["notes"], list):
        detokenized_data["notes"] = detokenize(detokenized_data["notes"])

    print("\nData after PII Detokenization (simulated) and general detokenization:")
    for key, value in detokenized_data.items():
        print(f"  {key}: {value}")

    print("\n--- Demo Complete ---")

if __name__ == "__main__":
    run_demo()
