# pii_tokenizer/tokenizer.py

def tokenize(text: str) -> list[str]:
    """
    Tokenizes a given text string into a list of words.
    In a real-world scenario, this function would integrate with a PII
    detection and tokenization service. For example, it might replace
    detected names, email addresses, etc., with tokens.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    
    # In a production system, you would have more sophisticated logic here.
    # For example, using a library like spaCy or a custom regex engine
    # to find and replace PII entities with tokens.
    #
    # Example:
    # pii_service.tokenize(text) -> returns text with PII replaced by tokens
    
    # For this demo, we'll stick to simple splitting.
    return text.split()

def detokenize(tokens: list[str]) -> str:
    """
    Detokenizes a list of tokens back into a single string.
    In a real-world scenario, this would call a service to replace the
    tokens back with their original PII values.
    """
    if not isinstance(tokens, list) or not all(isinstance(token, str) for token in tokens):
        raise TypeError("Input must be a list of strings.")

    # In a production system, you would call a detokenization service.
    #
    # Example:
    # pii_service.detokenize(tokens) -> returns text with original PII
    
    # For this demo, we'll just join the tokens.
    return " ".join(tokens)
