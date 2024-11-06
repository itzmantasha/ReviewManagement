from flask import Flask, request, jsonify
from models.season import Season  # Ensure you have a Season model defined
from daos.season_daos import load_season_data, save_season_data

app = Flask(__name__)

@app.route('/seasons', methods=['POST'])
def add_season():
    """Add a new season."""
    data = request.json
    try:
        new_season = Season(
            uniqueid=data['uniqueid'],
            name=data['name'],
            number=data['number'],
            rating=data['rating'],
            description=data['description'],
            review=data['review'],
            link=data['link']
        )
        save_season_data([new_season.to_dict()])  # Ensure to_dict method exists in your model
        return jsonify({'message': 'Season added successfully!', 'uniqueid': new_season.uniqueid}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/seasons/<string:name>', methods=['PUT'])
def update_season(name):
    """Update an existing season by name."""
    data = request.json
    seasons_list = load_season_data()  # Load existing seasons
    season_to_update = next((s for s in seasons_list if s['name'].lower() == name.lower()), None)

    if not season_to_update:
        return jsonify({'message': 'Season not found!'}), 404

    # Update the season details
    season_to_update['number'] = data.get('number', season_to_update['number'])
    season_to_update['rating'] = data.get('rating', season_to_update['rating'])
    season_to_update['description'] = data.get('description', season_to_update['description'])
    season_to_update['review'] = data.get('review', season_to_update['review'])
    season_to_update['link'] = data.get('link', season_to_update['link'])

    save_season_data(seasons_list)  # Save the updated list
    return jsonify({'message': 'Season updated successfully!'}), 200

@app.route('/seasons/<string:name>', methods=['DELETE'])
def delete_season(name):
    """Delete a season by name."""
    seasons_list = load_season_data()  # Load existing seasons
    season_to_delete = next((s for s in seasons_list if s['name'].lower() == name.lower()), None)

    if not season_to_delete:
        return jsonify({'message': 'Season not found!'}), 404

    seasons_list = [s for s in seasons_list if s['name'].lower() != name.lower()]
    save_season_data(seasons_list)  # Save the updated list
    return jsonify({'message': 'Season deleted successfully!'}), 200

@app.route('/seasons/search/<string:name>', methods=['GET'])
def fetch_season_by_name(name):
    """Fetch a season by name."""
    seasons_list = load_season_data()  # Load existing seasons
    season_found = [s for s in seasons_list if s['name'].lower() == name.lower()]

    if not season_found:
        return jsonify({'message': 'No season found!'}), 404

    return jsonify(season_found), 200

if __name__ == '__main__':
    app.run(debug=True)
