
from app.daos.series_dao import SeriesDAO
from app.models.series import Series

import uuid

class SeriesService:
    def __init__(self):
        self.series_dao = SeriesDAO()
        self.series_dao.create_table()  # Ensure the table exists when the service is initialized

    def add_series(self, series_data):
        """Add a new series after validating the data."""
        #  required fields
        required_fields = ['name', 'genre', 'cast', 'director', 'seasons', 'description', 'language', 'availability', 'release_year', 'country', 'duration', 'awards']
        for field in required_fields:
            if field not in series_data:
                raise ValueError(f"Missing required field: {field}")

        #  Series model object
        series = Series(**series_data)
        self.series_dao.save_series(series)

    def get_series_by_name(self, series_name):
        """Fetch a series by its name."""
        return self.series_dao.fetch_series_by_name(series_name)

    def update_series_by_name(self, name, updated_series_data):
        """Update an existing series in the fseries table by name, preserving other columns."""

        # Fetch existing series data from the database
        existing_series = self.series_dao.fetch_series_by_name(name)
        if not existing_series:
            raise ValueError(f"Series '{name}' not found.")

        # Prepare the updated data by merging the existing data and the provided update data
        updated_values = {
            'genre': updated_series_data.get('genre', existing_series.genre),
            'cast_members': updated_series_data.get('cast_members', existing_series.cast_members),
            'director': updated_series_data.get('director', existing_series.director),
            'seasons': updated_series_data.get('seasons', existing_series.seasons),
            'description': updated_series_data.get('description', existing_series.description),
            'language': updated_series_data.get('language', existing_series.language),
            'availability': updated_series_data.get('availability', existing_series.availability),
            'release_year': updated_series_data.get('release_year', existing_series.release_year),
            'country': updated_series_data.get('country', existing_series.country),
            'duration': updated_series_data.get('duration', existing_series.duration),
            'awards': updated_series_data.get('awards', existing_series.awards)
        }

        # Now, update
        connection = self.series_dao.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('''
                UPDATE fseries SET 
                    genre = %s, 
                    cast_members = %s, 
                    director = %s, 
                    seasons = %s, 
                    description = %s, 
                    language = %s, 
                    availability = %s, 
                    release_year = %s, 
                    country = %s, 
                    duration = %s, 
                    awards = %s
                WHERE name = %s
            ''', (
                updated_values['genre'],
                updated_values['cast_members'],
                updated_values['director'],
                updated_values['seasons'],
                updated_values['description'],
                updated_values['language'],
                updated_values['availability'],
                updated_values['release_year'],
                updated_values['country'],
                updated_values['duration'],
                updated_values['awards'],
                name
            ))
            connection.commit()
        finally:
            connection.close()

    def delete_series(self, series_name):
        """Delete a series by its name."""
        self.series_dao.delete_series_by_name(series_name)
