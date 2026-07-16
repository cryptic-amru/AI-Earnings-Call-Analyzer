import re

def clean_transcript(text):
    # Remove extra whitespace
    text = re.sub(r"\n{3,}", "\n\n", text)  # Replace 3 or more newlines with 2 newlines
    
    # Remove any leading/trailing newlines
    text = text.strip()
    
    # Replace multiple consecutive newlines with a single newline
    text = re.sub(r"[\t]+", " ", text)  # Replace tabs with a single space
    
    return text