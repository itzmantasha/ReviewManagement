from flask import Flask, request, jsonify
from psycopg2 import sql
import psycopg2
import uuid
from datetime import datetime

app = Flask(__name__)

# Database connection function
def create_connection():
    try:
        conn = psycopg2.connect(
            dbname="review_db",
            user="ganesh",
            password="",  
            host="localhost",
            port="5432"
        )
        return conn
    except Exception as e:
        print(f"Error: {e}")
        return None

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Reviews API! Use /review endpoints to interact with reviews."})

# Route to create a new review (POST method)
@app.route('/review', methods=['POST'])
def create_review():
    data = request.get_json()
    unique_id = str(uuid.uuid4())  # Generate a unique UUID
    title = data.get('title')
    content_type = data.get('content_type')
    rating = data.get('rating')
    review_text = data.get('review_text')
    reviewer = data.get('reviewer')
    platform = data.get('platform')
    review_date = datetime.now().date()  # Current date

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

# Route to get a review by unique ID (GET method)
@app.route('/review/<string:unique_id>', methods=['GET'])
def get_review(unique_id):
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            select_query = 'SELECT * FROM reviews WHERE unique_id = %s'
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
                    "review_date": review[7].strftime('%Y-%m-%d')
                }
                return jsonify(review_data), 200
            else:
                return jsonify({"message": "Review not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

# Route to update a review by unique ID (PUT method)
@app.route('/review/<string:unique_id>', methods=['PUT'])
def update_review(unique_id):
    data = request.get_json()
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            update_data = {k: v for k, v in data.items() if v is not None}
            set_clause = ", ".join([f"{key} = %s" for key in update_data.keys()])
            update_query = sql.SQL(f'UPDATE reviews SET {set_clause} WHERE unique_id = %s')
            cur.execute(update_query, list(update_data.values()) + [unique_id])
            conn.commit()
            if cur.rowcount > 0:
                return jsonify({"message": f"Review with ID '{unique_id}' updated successfully!"}), 200
            else:
                return jsonify({"message": "Review not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

# Route to delete a review by unique ID (DELETE method)
@app.route('/review/<string:unique_id>', methods=['DELETE'])
def delete_review(unique_id):
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            delete_query = 'DELETE FROM reviews WHERE unique_id = %s'
            cur.execute(delete_query, (unique_id,))
            conn.commit()
            if cur.rowcount > 0:
                return jsonify({"message": f"Review with ID '{unique_id}' deleted successfully!"}), 200
            else:
                return jsonify({"message": "Review not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

# Route to delete a review by title (DELETE method)
@app.route('/review/title/<string:title>', methods=['DELETE'])
def delete_review_by_title(title):
    conn = create_connection()
    if conn:
        cur = conn.cursor()
        try:
            delete_query = 'DELETE FROM reviews WHERE title = %s'
            cur.execute(delete_query, (title,))
            conn.commit()
            if cur.rowcount > 0:
                return jsonify({"message": f"Review with title '{title}' deleted successfully!"}), 200
            else:
                return jsonify({"message": "Review not found"}), 404
        except Exception as e:
            return jsonify({"error": str(e)}), 500
        finally:
            cur.close()
            conn.close()
    return jsonify({"error": "Database connection failed."}), 500

if __name__ == '__main__':
    app.run(debug=True)
