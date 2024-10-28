

import os
import json

def load_reviews_from_json(filename="reviews.json"):
    """Load existing reviews from the JSON file if it exists."""
    if os.path.exists(filename):
        with open(filename, 'r') as json_file:
            try:
                return json.load(json_file)
            except json.JSONDecodeError:
                return []
    return []

def save_reviews_to_json(reviews, filename="reviews.json"):
    """Save reviews to the JSON file."""
    with open(filename, 'w') as json_file:
        json.dump(reviews, json_file, indent=4)
