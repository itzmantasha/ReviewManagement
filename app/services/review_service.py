from daos.review_dao import insert_review_to_db, update_review_in_db, delete_review_from_db, find_review_in_db
import uuid
from datetime import datetime
from utility import load_review_from_json, save_review_to_json
from models.review import Review

def create_review(title, content_type, rating, review_text, reviewer, platform):
    """Create a new review entry in both PostgreSQL and JSON file with a generated UUID."""
    unique_id = str(uuid.uuid4())  # Generate a UUID for unique_id
    review = Review(unique_id, title, content_type, rating, review_text, reviewer, platform, datetime.now())

    # Insert review into PostgreSQL
    insert_review_to_db(review)

    # Save the review to JSON file
    reviews = load_review_from_json()
    reviews.append(review.to_dict())
    save_review_to_json(reviews)

    print(f"Review created with unique_id: {unique_id}")

def update_review(name, **kwargs):
    """Update an existing review entry by name, fetch the UUID and update the review."""
    review = find_review_in_db(name)
    if review:
        unique_id = review.unique_id
        update_review_in_db(unique_id, kwargs)

        # Now update the JSON file
        reviews = load_review_from_json()
        for review in reviews:
            if review["unique_id"] == unique_id:
                for key, value in kwargs.items():
                    if key in review:
                        review[key] = value
                save_review_to_json(reviews)
                return True
        return False
    else:
        print("Review not found by the given name.")
        return False

def delete_review(name):
    """Delete a review entry by name, fetch the UUID and delete the review."""
    review = find_review_in_db(name)
    if review:
        unique_id = review.unique_id
        delete_review_from_db(unique_id)

        # Delete the review from JSON file
        reviews = load_review_from_json()
        updated_reviews = [r for r in reviews if r["unique_id"] != unique_id]
        save_review_to_json(updated_reviews)

        print(f"Review with unique_id {unique_id} deleted successfully.")
    else:
        print("Review not found by the given name.")

def find_review(name):
    """Find a review entry in both PostgreSQL and JSON file by name."""
    review = find_review_in_db(name)
    if review:
        return review.to_dict()

    reviews = load_review_from_json()
    for review in reviews:
        if review["title"] == name:
            return review
    return None
