

from utility import load_reviews_from_json, save_reviews_to_json
from Review_Service import Review
import db
from db import create_connection
from datetime import datetime
import uuid
import json
import psycopg2


def create_review(title, content_type, rating, review_text, reviewer, platform):
    """Create a new review entry in both PostgreSQL and JSON file with a generated UUID."""
    
    unique_id = str(uuid.uuid4())  # Generate a UUID for unique_id
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return

    cur = conn.cursor()
    insert_query = """
        INSERT INTO reviews (unique_id, title, content_type, rating, review_text, reviewer, platform, review_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
    """
    cur.execute(insert_query, (unique_id, title, content_type, rating, review_text, reviewer, platform, datetime.now()))
    conn.commit()
    cur.close()
    conn.close()

    # Now save the review to the JSON file
    reviews = load_reviews_from_json()
    new_review = Review(unique_id, title, content_type, rating, review_text, reviewer, platform)
    reviews.append(new_review.to_dict())
    save_reviews_to_json(reviews)

    print(f"Review created with unique_id: {unique_id}")

def update_review(name, **kwargs):
    """Update an existing review entry by name, fetch the UUID and update the review."""
    
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return False

    cur = conn.cursor()
    find_query = "SELECT unique_id FROM reviews WHERE title = %s"
    cur.execute(find_query, (name,))
    result = cur.fetchone()
    
    if result:
        unique_id = result[0]  # Extract UUID from result

        # Proceed with the update using the fetched UUID
        set_clause = ', '.join([f"{key} = %s" for key in kwargs.keys()])
        update_query = f"UPDATE reviews SET {set_clause} WHERE unique_id = %s"
        values = list(kwargs.values())
        values.append(unique_id)
        cur.execute(update_query, values)
        conn.commit()

        cur.close()
        conn.close()

        # Now update the JSON file
        reviews = load_reviews_from_json()
        for review in reviews:
            if review["unique_id"] == unique_id:
                for key, value in kwargs.items():
                    if key in review:
                        review[key] = value
                save_reviews_to_json(reviews)
                return True

        return False
    else:
        print("Review not found by the given name.")
        return False

def delete_review(name):
    """Delete a review entry by name, fetch the UUID and delete the review."""
    
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return

    cur = conn.cursor()
    find_query = "SELECT unique_id FROM reviews WHERE title = %s"
    cur.execute(find_query, (name,))
    result = cur.fetchone()
    
    if result:
        unique_id = result[0]  # Extract UUID from result

        # Proceed with the delete using the fetched UUID
        delete_query = "DELETE FROM reviews WHERE unique_id = %s"
        cur.execute(delete_query, (unique_id,))
        conn.commit()

        cur.close()
        conn.close()

        # Now delete the review from the JSON file
        reviews = load_reviews_from_json()
        updated_reviews = [review for review in reviews if review["unique_id"] != unique_id]
        save_reviews_to_json(updated_reviews)

        print(f"Review with unique_id {unique_id} deleted successfully.")
    else:
        print("Review not found by the given name.")


    

def find_review(name):
    """Find a review entry in both PostgreSQL and JSON file by name."""
    
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return None

    cur = conn.cursor()
    find_query = "SELECT * FROM reviews WHERE title = %s"
    cur.execute(find_query, (name,))
    review = cur.fetchone()
    
    cur.close()
    conn.close()

    if review:
        return {
            "unique_id": review[0],
            "title": review[1],
            "content_type": review[2],
            "rating": review[3],
            "review_text": review[4],
            "reviewer": review[5],
            "platform": review[6],
            "review_date": review[7]
        }

    # If not found in the database, try to find it in the JSON file
    reviews = load_reviews_from_json()
    for review in reviews:
        if review["title"] == name:
            return review

    return None

