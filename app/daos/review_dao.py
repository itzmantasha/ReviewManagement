# review_manager.py
from db import create_connection
from models.review import Review
from datetime import datetime
import uuid


def create_reviews_table():
    """Create the reviews table if it does not exist."""
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return

    cur = conn.cursor()

    create_table_query = """
    CREATE TABLE IF NOT EXISTS reviews (
        unique_id UUID PRIMARY KEY,
        title TEXT NOT NULL,
        content_type TEXT NOT NULL,
        rating INTEGER NOT NULL,
        review_text TEXT,
        reviewer TEXT,
        platform TEXT,
        review_date DATE NOT NULL
    );
    """

    try:
        cur.execute(create_table_query)
        conn.commit()
        print("Reviews table created or already exists.")
    except Exception as e:
        print(f"Error creating table: {e}")
    finally:
        cur.close()
        conn.close()


def insert_review_to_db(review):
    """Insert a new review entry into the PostgreSQL database."""
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return

    cur = conn.cursor()
    insert_query = """
        INSERT INTO reviews (unique_id, title, content_type, rating, review_text, reviewer, platform, review_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
    """
    cur.execute(insert_query, (review.unique_id, review.title, review.content_type, review.rating,
                               review.review_text, review.reviewer, review.platform, review.review_date))
    conn.commit()
    cur.close()
    conn.close()


def update_review_in_db(unique_id, kwargs):
    """Update an existing review entry in the PostgreSQL database."""
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return False

    cur = conn.cursor()
    set_clause = ', '.join([f"{key} = %s" for key in kwargs.keys()])
    update_query = f"UPDATE reviews SET {set_clause} WHERE unique_id = %s"
    values = list(kwargs.values())
    values.append(unique_id)
    cur.execute(update_query, values)
    conn.commit()
    cur.close()
    conn.close()
    return True


def delete_review_from_db(unique_id):
    """Delete a review entry from the PostgreSQL database."""
    conn = create_connection()
    if conn is None:
        print("Failed to connect to the database.")
        return

    cur = conn.cursor()
    delete_query = "DELETE FROM reviews WHERE unique_id = %s"
    cur.execute(delete_query, (unique_id,))
    conn.commit()
    cur.close()
    conn.close()


def find_review_in_db(name):
    """Find a review by name from the PostgreSQL database."""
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
        return Review(**dict(zip([desc[0] for desc in cur.description], review)))
    return None


# Example of usage:
create_reviews_table()
