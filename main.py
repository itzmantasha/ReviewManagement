from flask import Flask
from services.review_service import create_review, update_review, delete_review, find_review

app = Flask(__name__)



@app.route('/api/reviews', methods=['POST'])
def add_review():
    data = request.json
    create_review(**data)
    return jsonify({"message": "Review added"}), 201

@app.route('/api/reviews/<name>', methods=['GET'])
def get_review(name):
    review = find_review(name)
    if review:
        return jsonify(review)
    return jsonify({"error": "Review not found"}), 404

@app.route('/api/reviews/<name>', methods=['PUT'])
def update_review_route(name):
    data = request.json
    if update_review(name, **data):
        return jsonify({"message": "Review updated"})
    return jsonify({"error": "Review not found"}), 404

@app.route('/api/reviews/<name>', methods=['DELETE'])
def delete_review_route(name):
    delete_review(name)
    return jsonify({"message": "Review deleted"})


if __name__ == "__main__":
    app.run(debug=True)
