import json

def load_data(file_path='db.json'):
    """Load data from a JSON file."""
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error loading data: {e}")
        return []

def save_data(data, file_path='db.json'):
    """Save data to a JSON file."""
    try:
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        print(f"Error saving data: {e}")
