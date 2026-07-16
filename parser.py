import json

def parse_response(response):
    """
    Converts Gemini Json text into a Python dictionary.
    """
    try:
        data = json.loads(response)
        return data
    
    except json.JSONDecodeError as e:
        print(f"JSON error: {e}")
        return None