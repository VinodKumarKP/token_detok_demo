# Tokenization and Detokenization Scan Report

**Project:** token_detok_demo  
**Scan Date:** 2025-01-24  
**Scanned Path:** /Users/vinodkumarkp/PycharmProjects/token_detok_demo

---

## Executive Summary

This project contains **tokenization** and **detokenization** functionality for handling PII (Personally Identifiable Information) in ETL pipelines. The scan identified **3 ETL scripts** and **2 core tokenization modules** that process sensitive data columns.

### Key Findings:
- ✅ **2 columns are tokenized**: `name`, `email`
- ✅ **2 columns are detokenized**: `name`, `email`
- ✅ **1 script handles non-PII data**: No tokenization applied
- ⚠️ **Security Note**: Current implementation uses simple hashing for demo purposes

---

## Detailed Analysis

### 1. ETL Scripts with Tokenization

#### 1.1 **etl_tokenize.py** - Tokenization Script
**Location:** `/Users/vinodkumarkp/PycharmProjects/token_detok_demo/python/etl_scripts/etl_tokenize.py`

**Purpose:** Tokenizes PII columns in CSV data files

**Columns Tokenized:**
| Column Name | Tokenization Method | Token Format |
|-------------|---------------------|--------------|
| `name` | Hash-based | `TOKEN_NAME_{hash_value}` |
| `email` | Hash-based | `TOKEN_EMAIL_{hash_value}` |

**Code Snippet:**
```python
pii_columns = ['name', 'email'] # Columns identified as PII

for col in pii_columns:
    if col in df.columns:
        print(f"Tokenizing column: '{col}'")
        if col == 'name':
            df[col] = df[col].apply(lambda x: f"TOKEN_NAME_{hash(x)}" if pd.notna(x) else x)
        elif col == 'email':
            df[col] = df[col].apply(lambda x: f"TOKEN_EMAIL_{hash(x)}" if pd.notna(x) else x)
```

**Input Data:** `data_with_pii.csv`
```csv
user_id,name,email,transaction_amount
1,John Doe,john.doe@example.com,100.50
2,Jane Smith,jane.smith@example.com,250.75
3,Peter Jones,peter.jones@example.com,50.00
```

**Output Data:** `data_tokenized.csv` (expected)
```csv
user_id,name,email,transaction_amount
1,TOKEN_NAME_1,TOKEN_EMAIL_1,100.50
2,TOKEN_NAME_2,TOKEN_EMAIL_2,250.75
3,TOKEN_NAME_3,TOKEN_EMAIL_3,50.00
```

---

#### 1.2 **etl_detokenize.py** - Detokenization Script
**Location:** `/Users/vinodkumarkp/PycharmProjects/token_detok_demo/python/etl_scripts/etl_detokenize.py`

**Purpose:** Detokenizes PII columns from tokenized data

**Columns Detokenized:**
| Column Name | Detokenization Method | Source |
|-------------|----------------------|--------|
| `name` | Token vault lookup | `TOKEN_VAULT` dictionary |
| `email` | Token vault lookup | `TOKEN_VAULT` dictionary |

**Code Snippet:**
```python
TOKEN_VAULT = {
    "TOKEN_NAME_1": "John Doe",
    "TOKEN_EMAIL_1": "john.doe@example.com",
    "TOKEN_NAME_2": "Jane Smith",
    "TOKEN_EMAIL_2": "jane.smith@example.com",
    "TOKEN_NAME_3": "Peter Jones",
    "TOKEN_EMAIL_3": "peter.jones@example.com",
}

pii_columns = ['name', 'email'] # Columns identified as PII

for col in pii_columns:
    if col in df.columns:
        print(f"Detokenizing column: '{col}'")
        df[col] = df[col].apply(lambda x: detokenize_value(x) if pd.notna(x) else x)
```

**Input Data:** `data_tokenized.csv`
**Output:** Original PII values restored from token vault

---

#### 1.3 **etl_no_pii.py** - Non-PII Data Handler
**Location:** `/Users/vinodkumarkp/PycharmProjects/token_detok_demo/python/etl_scripts/etl_no_pii.py`

**Purpose:** Loads data without PII - **NO TOKENIZATION APPLIED**

**Columns Processed:**
- `product_id` - No tokenization
- `category` - No tokenization
- `sales_amount` - No tokenization

**Input Data:** `data_no_pii.csv`
```csv
product_id,category,sales_amount
101,Electronics,1500.00
102,Clothing,800.50
103,Groceries,300.25
```

---

### 2. Core Tokenization Modules

#### 2.1 **tokenizer.py** - Core Tokenization Library
**Location:** `/Users/vinodkumarkp/PycharmProjects/token_detok_demo/python/src/pii_tokenizer/tokenizer.py`

**Functions:**
1. **`tokenize(text: str) -> list[str]`**
   - Purpose: Tokenizes text into words (general text tokenization)
   - Method: Simple `text.split()`
   - Note: This is for general text, not PII tokenization

2. **`detokenize(tokens: list[str]) -> str`**
   - Purpose: Joins tokens back into text
   - Method: `" ".join(tokens)`
   - Note: This is for general text, not PII detokenization

**Code:**
```python
def tokenize(text: str) -> list[str]:
    """Tokenizes a given text string into a list of words."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    return text.split()

def detokenize(tokens: list[str]) -> str:
    """Detokenizes a list of tokens back into a single string."""
    if not isinstance(tokens, list) or not all(isinstance(token, str) for token in tokens):
        raise TypeError("Input must be a list of strings.")
    return " ".join(tokens)
```

---

#### 2.2 **main.py** (Root Level) - Simple Tokenizer Demo
**Location:** `/Users/vinodkumarkp/PycharmProjects/token_detok_demo/main.py`

**Purpose:** Demonstrates basic text tokenization (not PII-specific)

**Example:**
```python
sample_text = "This is a sample sentence for tokenization and detokenization."
tokens = tokenize(sample_text)  # ['This', 'is', 'a', 'sample', ...]
detokenized_text = detokenize(tokens)  # "This is a sample sentence..."
```

---

#### 2.3 **main.py** (Python Package) - PII Demo
**Location:** `/Users/vinodkumarkp/PycharmProjects/token_detok_demo/python/main.py`

**Purpose:** Demonstrates PII tokenization in a simulated ETL flow

**PII Fields Tokenized:**
| Field | Token Format | Example |
|-------|--------------|---------|
| `name` | `TOKEN_NAME_{hash}` | `TOKEN_NAME_-1234567890` |
| `email` | `TOKEN_EMAIL_{hash}` | `TOKEN_EMAIL_9876543210` |
| `address` | `TOKEN_ADDRESS_{hash}` | `TOKEN_ADDRESS_1122334455` |
| `notes` | Word tokenization | `['This', 'is', 'a', 'sample', 'note']` |

**Sample Data:**
```python
sample_data = {
    "record_id": "12345",
    "name": "Alice Wonderland",
    "email": "alice.w@example.com",
    "address": "123 Rabbit Hole, Fantasyland",
    "notes": "This is a sample note with some general information."
}
```

---

## Summary Table: All Tokenized/Detokenized Columns

| Script/Module | Column Name | Operation | Method | Token Format |
|---------------|-------------|-----------|--------|--------------|
| `etl_tokenize.py` | `name` | Tokenize | Hash-based | `TOKEN_NAME_{hash}` |
| `etl_tokenize.py` | `email` | Tokenize | Hash-based | `TOKEN_EMAIL_{hash}` |
| `etl_detokenize.py` | `name` | Detokenize | Vault lookup | Original value |
| `etl_detokenize.py` | `email` | Detokenize | Vault lookup | Original value |
| `python/main.py` | `name` | Tokenize | Hash-based | `TOKEN_NAME_{hash}` |
| `python/main.py` | `email` | Tokenize | Hash-based | `TOKEN_EMAIL_{hash}` |
| `python/main.py` | `address` | Tokenize | Hash-based | `TOKEN_ADDRESS_{hash}` |
| `python/main.py` | `notes` | Tokenize | Word split | List of words |

---

## Data Flow Diagram

```
┌─────────────────────────┐
│  data_with_pii.csv      │
│  - user_id              │
│  - name (PII)           │
│  - email (PII)          │
│  - transaction_amount   │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  etl_tokenize.py        │
│  Tokenizes:             │
│  - name → TOKEN_NAME_*  │
│  - email → TOKEN_EMAIL_*│
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  data_tokenized.csv     │
│  - user_id              │
│  - name (TOKENIZED)     │
│  - email (TOKENIZED)    │
│  - transaction_amount   │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  etl_detokenize.py      │
│  Detokenizes using:     │
│  - TOKEN_VAULT lookup   │
└───────────┬─────────────┘
            │
            ▼
┌─────────────────────────┐
│  Original PII Restored  │
│  - name (ORIGINAL)      │
│  - email (ORIGINAL)     │
└─────────────────────────┘
```

---

## Security Considerations

### ⚠️ Current Implementation (Demo/Development)
1. **Hash-based tokenization**: Uses Python's built-in `hash()` function
   - ❌ Not cryptographically secure
   - ❌ Hash values can vary between Python sessions
   - ❌ Not suitable for production

2. **Token Vault**: Hardcoded dictionary in code
   - ❌ Not secure for production
   - ❌ No encryption
   - ❌ Limited to predefined tokens

### ✅ Production Recommendations
1. **Use a secure tokenization service** (e.g., AWS Macie, Protegrity, TokenEx)
2. **Implement proper key management** (e.g., AWS KMS, HashiCorp Vault)
3. **Use format-preserving encryption** (FPE) for maintaining data format
4. **Store token mappings in a secure database** with encryption at rest
5. **Implement access controls** and audit logging
6. **Use deterministic tokenization** for consistent token generation

---

## File Structure

```
token_detok_demo/
├── README.md
├── main.py                          # Simple tokenizer demo
└── python/
    ├── main.py                      # PII tokenization demo
    ├── data/
    │   ├── data_with_pii.csv       # Input: Contains PII
    │   ├── data_tokenized.csv      # Output: Tokenized PII
    │   └── data_no_pii.csv         # Input: No PII
    ├── etl_scripts/
    │   ├── etl_tokenize.py         # ✅ TOKENIZES: name, email
    │   ├── etl_detokenize.py       # ✅ DETOKENIZES: name, email
    │   └── etl_no_pii.py           # ❌ NO TOKENIZATION
    └── src/
        └── pii_tokenizer/
            ├── __init__.py
            └── tokenizer.py         # Core tokenization functions
```

---

## Recommendations

### For Development
1. ✅ Current structure is well-organized for demo purposes
2. ✅ Clear separation between PII and non-PII data
3. ✅ Good documentation in code comments

### For Production
1. 🔒 Replace hash-based tokenization with secure tokenization service
2. 🔒 Implement proper token vault with encryption
3. 🔒 Add audit logging for all tokenization/detokenization operations
4. 🔒 Implement role-based access control (RBAC)
5. 🔒 Add data masking for logs and error messages
6. 🔒 Implement token expiration and rotation policies
7. 📊 Add monitoring and alerting for tokenization failures
8. 🧪 Add comprehensive unit and integration tests
9. 📝 Document compliance requirements (GDPR, HIPAA, etc.)

---

## Conclusion

The project successfully demonstrates tokenization and detokenization concepts for PII data in ETL pipelines. The implementation clearly identifies and processes **2 PII columns** (`name` and `email`) through dedicated tokenization and detokenization scripts. However, the current implementation is suitable only for **demonstration purposes** and requires significant security enhancements before production deployment.

**Total Scripts Analyzed:** 7 Python files  
**Scripts with Tokenization:** 3 files  
**Scripts with Detokenization:** 2 files  
**PII Columns Identified:** 2 columns (name, email)  
**Non-PII Scripts:** 1 file

---

**Report Generated By:** Automated Tokenization Scanner  
**Contact:** For questions about this report, please contact the development team.
