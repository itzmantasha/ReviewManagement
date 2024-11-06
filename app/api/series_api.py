from flask import Flask, request, jsonify
from app.services.series_service  import SeriesService

from app.daos.series_dao import SeriesDAO
app = Flask(__name__)
series_service = SeriesService()

@app.route('/series', methods=['POST'])
def add_series_api():
    """API endpoint to add a new series."""
    try:
        series_data = request.get_json()
        series_service.add_series(series_data)
        return jsonify({"message": "Series added successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/series/<string:name>', methods=['GET'])
def get_series_api(name):
    """API endpoint to fetch a series by name."""
    try:
        result = series_service.get_series_by_name(name)
        if result:
            return jsonify(result.to_dict()), 200
        else:
            return jsonify({"message": f"No series found with the name '{name}'"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/series/<string:name>', methods=['PUT'])
def update_series_api(name):
    """API endpoint to update a series by name."""
    try:
        update_data = request.get_json()
        series_service.update_series_by_name(name, update_data)
        return jsonify({"message": f"Series '{name}' updated successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/series/<string:name>', methods=['DELETE'])
def delete_series_api(name):
    """API endpoint to delete a series by name."""
    try:
        series_service.delete_series(name)
        return jsonify({"message": f"Series '{name}' deleted successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=8082)
