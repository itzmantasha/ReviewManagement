from flask import Flask, request, jsonify
from ..services.services import  add_series

app = Flask(__name__)

@app.route('/series', methods=['POST'])
def add_series_api():
    """API endpoint to add a new series."""
    try:
        series_data = request.get_json()
        add_series(series_data)
        return jsonify({"message": "Series added successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

'''@app.route('/series/<string:name>', methods=['GET'])
def get_series_api(name):
    """API endpoint to fetch a series by name."""
    try:
        result = fetch_series_by_name(name)
        if result:
            return jsonify(result), 200
        else:
            return jsonify({"message": f"No series found with the name '{name}'"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/series/<string:name>', methods=['PUT'])
def update_series_api(name):
    """API endpoint to update a series by name."""
    try:
        update_data = request.get_json()
        update_series(name, update_data)
        return jsonify({"message": f"Series '{name}' updated successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/series/<string:name>', methods=['DELETE'])
def delete_series_api(name):
    """API endpoint to delete a series by name."""
    try:
        delete_series(name)
        return jsonify({"message": f"Series '{name}' deleted successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500'''

if __name__ == '__main__':
    app.run(debug=True)
