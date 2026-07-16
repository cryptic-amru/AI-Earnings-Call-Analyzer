def chunk_text(text, chunk_size=8000):
    """
    Splits the text into chunks of specified size.
    """
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])
    return chunks