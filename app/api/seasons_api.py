from flask import Flask, request, jsonify
from services.seasons_service import SeasonsService
from daos.seasons_dao import SeasonsDAO

app = Flask(__name__)

# Initialize DAO and Service
dao = SeasonsDAO()
service = SeasonsService(dao)

@app.route('/seasons', methods=['POST'])
def add_season():
    season_data = request.get_json()
    try:
        # Assuming `add_season` returns the season's uniqueid (now called season_id)
        season_id = service.add_season(season_data)
        return jsonify({"season_id": season_id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/seasons/<uuid:season_id>', methods=['GET'])
def get_season(season_id):  # Changed to season_id
    season = service.get_season(season_id)  # Changed to season_id
    if season:
        return jsonify(season.to_dict()), 200
    return jsonify({"error": "Season not found"}), 404

@app.route('/seasons', methods=['GET'])
def get_all_seasons():
    seasons = service.get_all_seasons()
    return jsonify([season.to_dict() for season in seasons]), 200

@app.route('/seasons/<uuid:season_id>', methods=['DELETE'])
def delete_season(season_id):  # Changed to season_id
    try:
        service.delete_season(season_id)  # Changed to season_id
        return jsonify({"message": "Season deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/seasons/<uuid:season_id>', methods=['PUT'])
def update_season(season_id):  # Changed to season_id
    season_data = request.get_json()

    # Ensure required data is provided for the update
    if not all(key in season_data for key in ('name', 'number', 'rating', 'description', 'review', 'link')):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        # Call the service to update the season
        updated_season = service.update_season(season_id, season_data)  # Changed to season_id
        if updated_season:
            return jsonify(updated_season.to_dict()), 200
        return jsonify({"error": "Season not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
