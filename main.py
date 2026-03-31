def tokenize(text: str) -> list[str]:
    """
    Tokenizes a given text string into a list of words.
    For simplicity, this function splits the text by spaces.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    return text.split()

def detokenize(tokens: list[str]) -> str:
    """
    Detokenizes a list of tokens back into a single string.
    For simplicity, this function joins the tokens with spaces.
    """
    if not isinstance(tokens, list) or not all(isinstance(token, str) for token in tokens):
        raise TypeError("Input must be a list of strings.")
    return " ".join(tokens)

if __name__ == "__main__":
    sample_text = "This is a sample sentence for tokenization and detokenization."

    print(f"Original text: '{sample_text}'")

    # Tokenize the text
    tokens = tokenize(sample_text)
    print(f"Tokens: {tokens}")

    # Detokenize the tokens
    detokenized_text = detokenize(tokens)
    print(f"Detokenized text: '{detokenized_text}'")

    # Verify if detokenized text matches original
    if sample_text == detokenized_text:
        print("Tokenization and detokenization successful!")
    else:
        print("Mismatch between original and detokenized text.")

    # Example with different text
    another_text = "Hello world"
    tokens_2 = tokenize(another_text)
    detokenized_text_2 = detokenize(tokens_2)
    print(f"\nAnother example: '{another_text}' -> {tokens_2} -> '{detokenized_text_2}'")