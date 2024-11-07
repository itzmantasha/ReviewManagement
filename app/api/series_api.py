from flask import Flask, request, jsonify
from app.services.series_service import SeriesService
from parent.series.models.series import Series



#from app.daos.series_dao import SeriesDAO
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
def get_series(name):
    """API endpoint to fetch a series by its name."""
    try:
        series = series_service.get_series_by_name(name)
        if series:
            # Convert Series object to dictionary and return as JSON
            return jsonify(series.to_dict()), 200
        else:
            return jsonify({"error": "Series not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/series/<string:name>', methods=['PUT'])
def update_series(name):
    """API endpoint to update a series by name."""
    try:
        # Get the existing data for the series
        update_data = request.get_json()


        if not update_data:
            return jsonify({"error": "No data provided"}), 400

        # Call the service method to update the series in the database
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
