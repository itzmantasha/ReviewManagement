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
    """Save new reviews to the JSON file without losing existing ones."""
    existing_reviews = load_reviews_from_json(filename)  # Load existing reviews

    # Convert the new review objects to dictionaries and add to existing reviews
    new_reviews_list = [review.to_dict() for review in reviews]
    
    # Combine old and new reviews
    updated_reviews = existing_reviews + new_reviews_list
    
    # Save the combined reviews back to the file
    with open(filename, 'w') as json_file:
        json.dump(updated_reviews, json_file, indent=4)
