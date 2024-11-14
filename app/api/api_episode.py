from flask import Flask, Blueprint, request, jsonify
from service_episode import create_episode, delete_episode, find_episode, update_episode

# Define the blueprint for episode-related routes
api_episode_bp = Blueprint('api_episode', __name__)

# Create a new episode
@api_episode_bp.route('/episodes', methods=['POST'])
def create():
    data = request.get_json()
    result, status_code = create_episode(data)
    return jsonify(result), status_code

# Delete an episode by UUID
@api_episode_bp.route('/episodes', methods=['DELETE'])
def delete():
    episode_uuid = request.args.get('episode_uuid')
    result, status_code = delete_episode(episode_uuid)
    return jsonify(result), status_code

# Find an episode by UUID
@api_episode_bp.route('/episodes', methods=['GET'])
def find():
    episode_uuid = request.args.get('episode_uuid')
    result, status_code = find_episode(episode_uuid)
    return jsonify(result), status_code

# Update an existing episode
@api_episode_bp.route('/episodes', methods=['PUT'])
def update():
    episode_uuid = request.args.get('episode_uuid')
    data = request.get_json()
    result, status_code = update_episode(episode_uuid, data)
    return jsonify(result), status_code

# Initialize the Flask app and register the blueprint
app = Flask(__name__)
app.register_blueprint(api_episode_bp)

if __name__ == '__main__':
    app.run(debug=True)
