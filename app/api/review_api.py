from flask import Flask, request, jsonify
from psycopg2 import sql
import uuid
from datetime import datetime
from db import create_connection  # Import the database connection

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Reviews API! Use /review endpoints to interact with reviews."})

# Route to create a new review (POST method)
@app.route('/review', methods=['POST'])
def create_review():
    data = request.get_json()
    unique_id = str(uuid.uuid4())
    title = data.get('title')
    content_type = data.get('content_type')
    rating = data.get('rating')
    review_text = data.get('review_text')
    reviewer = data.get('reviewer')
    platform = data.get('platform')
    review_date = datetime.now().date()

    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            insert_query = '''
            INSERT INTO reviews (unique_id, title, content_type, rating, review_text, reviewer, platform, review_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            '''
            cur.execute(insert_query, (unique_id, title, content_type, rating, review_text, reviewer, platform, review_date))
            conn.commit()
            return jsonify({"message": f"Review '{title}' created successfully!"}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

# Route to get a review by its unique_id (GET method)
@app.route('/review/<unique_id>', methods=['GET'])
def get_review(unique_id):
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            select_query = '''
            SELECT * FROM reviews WHERE unique_id = %s
            '''
            cur.execute(select_query, (unique_id,))
            review = cur.fetchone()
            if review:
                review_data = {
                    "unique_id": review[0],
                    "title": review[1],
                    "content_type": review[2],
                    "rating": review[3],
                    "review_text": review[4],
                    "reviewer": review[5],
                    "platform": review[6],
                    "review_date": review[7].strftime("%Y-%m-%d")
                }
                return jsonify(review_data), 200
            else:
                return jsonify({"error": "Review not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

# Route to update a review by its unique_id (PUT method)
@app.route('/review/<unique_id>', methods=['PUT'])
def update_review(unique_id):
    data = request.get_json()

    conn = create_connection()
    if not conn:
        return jsonify({"error": "Database connection failed."}), 500

    cur = conn.cursor()
    try:
        # Fetch the existing review
        cur.execute("SELECT * FROM reviews WHERE unique_id = %s", (unique_id,))
        existing_review = cur.fetchone()

        if not existing_review:
            return jsonify({"error": "Review not found"}), 404

        # Prepare the updated values by keeping existing ones if not provided
        updated_values = {
            "title": data.get('title', existing_review[1]),
            "content_type": data.get('content_type', existing_review[2]),
            "rating": data.get('rating', existing_review[3]),
            "review_text": data.get('review_text', existing_review[4]),
            "reviewer": data.get('reviewer', existing_review[5]),
            "platform": data.get('platform', existing_review[6])
        }

        # Update the review with only the provided fields
        update_query = '''
        UPDATE reviews
        SET title = %s, content_type = %s, rating = %s, review_text = %s, reviewer = %s, platform = %s
        WHERE unique_id = %s
        '''
        cur.execute(update_query, (*updated_values.values(), unique_id))
        conn.commit()

        return jsonify({"message": f"Review '{updated_values['title']}' updated successfully!"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        cur.close()
        conn.close()


# Route to delete a review by its unique_id (DELETE method)
@app.route('/review/<unique_id>', methods=['DELETE'])
def delete_review(unique_id):
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            delete_query = '''
            DELETE FROM reviews WHERE unique_id = %s
            '''
            cur.execute(delete_query, (unique_id,))
            conn.commit()
            return jsonify({"message": f"Review with ID {unique_id} deleted successfully!"}), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

# Route to get all reviews (GET method)
@app.route('/reviews', methods=['GET'])
def get_reviews():
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            select_query = '''
            SELECT * FROM reviews
            '''
            cur.execute(select_query)
            reviews = cur.fetchall()
            review_list = []
            for review in reviews:
                review_data = {
                    "unique_id": review[0],
                    "title": review[1],
                    "content_type": review[2],
                    "rating": review[3],
                    "review_text": review[4],
                    "reviewer": review[5],
                    "platform": review[6],
                    "review_date": review[7].strftime("%Y-%m-%d")
                }
                review_list.append(review_data)
            return jsonify(review_list), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

if __name__ == '__main__':
    app.run(debug=True)
