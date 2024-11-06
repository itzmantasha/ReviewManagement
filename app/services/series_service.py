from app.daos.series_dao import SeriesDAO
from app.models.series import Series

class SeriesService:
    def __init__(self):
        self.series_dao = SeriesDAO()
        self.series_dao.create_table()  # Ensure the table exists when the service is initialized

    def add_series(self, series_data):
        """Add a new series after validating the data."""
        # Validate required fields
        required_fields = ['name', 'genre', 'cast', 'director', 'seasons', 'description', 'language', 'availability', 'release_year', 'country', 'duration', 'awards']
        for field in required_fields:
            if field not in series_data:
                raise ValueError(f"Missing required field: {field}")

        # Create a Series model object
        series = Series(**series_data)
        self.series_dao.save_series(series)

    def get_series_by_name(self, series_name):
        """Fetch a series by its name."""
        return self.series_dao.fetch_series_by_name(series_name)

    def update_series(self, series_name, update_data):
        """Update an existing series by name."""
        series = self.get_series_by_name(series_name)
        if not series:
            raise ValueError(f"No series found with name: {series_name}")

        # Merge existing series data with update data
        updated_series = Series(**{**series.to_dict(), **update_data})
        self.series_dao.update_series(series_name, updated_series)

    def delete_series(self, series_name):
        """Delete a series by its name."""
        self.series_dao.delete_series_by_name(series_name)
