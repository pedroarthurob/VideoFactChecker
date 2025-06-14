import re

def remove_json_blocks(text):
    # Remove ```json and ``` from the string
    pattern = r'```json|```'
    return re.sub(pattern, '', text)