import json
import os

def load_data_from_json(filename):
    """Load data from a JSON file."""
    if os.path.exists(filename):
        with open(filename, 'r') as json_file:
            try:
                return json.load(json_file)
            except json.JSONDecodeError:
                return []
    return []

def save_data_to_json(data, filename):
    """Save data to a JSON file."""
    with open(filename, 'w') as json_file:
        json.dump(data, json_file, indent=4)