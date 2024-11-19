from flask import Flask, request, jsonify
from review_service import create_review, update_review, delete_review, find_review
from daos.review_dao import find_all_reviews
from flask import Blueprint, request, jsonify

review_api = Blueprint('review_api', __name__)

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Reviews API! Use /review endpoints to interact with reviews."})

# Route to create a new review (POST method)
@app.route('/review', methods=['POST'])
def create_review_api():
    data = request.get_json()
    required_fields = ["title", "content_type", "rating", "review_text", "reviewer", "platform"]
    
    # Validate input data
    if not all(field in data for field in required_fields):
        return jsonify({"error": f"Missing required fields. Required fields are: {', '.join(required_fields)}"}), 400

    try:
        create_review(
            title=data["title"],
            content_type=data["content_type"],
            rating=data["rating"],
            review_text=data["review_text"],
            reviewer=data["reviewer"],
            platform=data["platform"],
        )
        return jsonify({"message": f"Review '{data['title']}' created successfully!"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Route to get a review by its unique_id (GET method)
@app.route('/review/<unique_id>', methods=['GET'])
def get_review_api(unique_id):
    try:
        review = find_review(unique_id)
        if review:
            return jsonify(review), 200
        else:
            return jsonify({"error": "Review not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Route to update a review by its unique_id (PUT method)
@app.route('/review/<unique_id>', methods=['PUT'])
def update_review_api(unique_id):
    data = request.get_json()
    try:
        updated = update_review(unique_id, **data)
        if updated:
            return jsonify({"message": f"Review with ID '{unique_id}' updated successfully!"}), 200
        else:
            return jsonify({"error": "Review not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Route to delete a review by its unique_id (DELETE method)
@app.route('/review/<unique_id>', methods=['DELETE'])
def delete_review_api(unique_id):
    try:
        deleted = delete_review(unique_id)
        if deleted:
            return jsonify({"message": f"Review with ID '{unique_id}' deleted successfully!"}), 200
        else:
            return jsonify({"error": "Review not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Route to get all reviews (GET method)
@app.route('/reviews', methods=['GET'])
def get_reviews_api():
    try:
        reviews = find_all_reviews()
        return jsonify(reviews), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
