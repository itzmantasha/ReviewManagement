import os
import uuid
import psycopg2
from app.models.series import Series


class SeriesDAO:
    def __init__(self):
        self.db_name = os.getenv('DB_NAME', 'postgres')
        self.db_user = os.getenv('DB_USER', 'postgres')
        self.db_password = os.getenv('POSTGRES_PASSWORD')
        self.db_host = os.getenv('DB_HOST', 'localhost')
        self.db_port = os.getenv('DB_PORT', '5432')

    def create_connection(self):
        """Create a connection to the PostgreSQL database."""
        try:
            connection = psycopg2.connect(
                dbname=self.db_name,
                user=self.db_user,
                password=self.db_password,
                host=self.db_host,
                port=self.db_port
            )
            return connection
        except psycopg2.Error as e:
            print(f"Error connecting to database: {e}")
            raise

    def create_table(self):
        """Create the fseries table if it doesn't exist."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS fseries (
                    series_id UUID PRIMARY KEY,
                    name TEXT NOT NULL UNIQUE,
                    genre TEXT NOT NULL,
                    cast_members TEXT,
                    director TEXT,
                    seasons INTEGER,
                    description TEXT,
                    language TEXT,
                    availability TEXT,
                    release_year INTEGER,
                    country TEXT,
                    duration INTEGER,
                    awards TEXT
                )
            ''')
            connection.commit()
        finally:
            connection.close()

    def save_series(self, series):
        """Save a series to the fseries database table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            series_id = uuid.uuid4()  # Generating a new UUID for series_id
            cursor.execute(''' 
                INSERT INTO fseries (series_id, name, genre, cast_members, director, seasons, description, language, availability, release_year, country, duration, awards)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ''', (str(series_id), series.name, series.genre, series.cast_members, series.director, series.seasons,
                  series.description, series.language, series.availability, series.release_year, series.country,
                  series.duration, series.awards))
            connection.commit()
        finally:
            connection.close()

    def fetch_series_by_name(self, name):
        """Fetch a series by its name from the fseries table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute(
                'SELECT  name, genre, cast_members, director, seasons, description, language, availability, release_year, country, duration, awards FROM fseries WHERE name = %s;',
                (name,))
            row = cursor.fetchone()
            if row:
                print(f"Fetched row: {row}")  # Debugging line
                return Series(*row)  # Unpacks the tuple to match the constructor's arguments
            return None
        finally:
            connection.close()

    def update_series_by_name(self, name, updated_series):
        """Update an existing series in the fseries table by name."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()

            # Create a list of fields that will be updated
            update_fields = []
            update_values = []

            # Check each field in the updated_series and prepare the update fields and values
            if 'genre' in updated_series:
                update_fields.append("genre = %s")
                update_values.append(updated_series['genre'])
            if 'cast_members' in updated_series:
                update_fields.append("cast_members = %s")
                update_values.append(updated_series['cast_members'])
            if 'director' in updated_series:
                update_fields.append("director = %s")
                update_values.append(updated_series['director'])
            if 'seasons' in updated_series:
                update_fields.append("seasons = %s")
                update_values.append(updated_series['seasons'])
            if 'description' in updated_series:
                update_fields.append("description = %s")
                update_values.append(updated_series['description'])
            if 'language' in updated_series:
                update_fields.append("language = %s")
                update_values.append(updated_series['language'])
            if 'availability' in updated_series:
                update_fields.append("availability = %s")
                update_values.append(updated_series['availability'])
            if 'release_year' in updated_series:
                update_fields.append("release_year = %s")
                update_values.append(updated_series['release_year'])
            if 'country' in updated_series:
                update_fields.append("country = %s")
                update_values.append(updated_series['country'])
            if 'duration' in updated_series:
                update_fields.append("duration = %s")
                update_values.append(updated_series['duration'])
            if 'awards' in updated_series:
                update_fields.append("awards = %s")
                update_values.append(updated_series['awards'])

            update_fields.append("name = %s")
            update_values.append(name)

            # Creating the SQL update query with dynamic fields
            query = f"UPDATE fseries SET {', '.join(update_fields)} WHERE name = %s"

            cursor.execute(query, tuple(update_values))
            connection.commit()

        finally:
            connection.close()
    def delete_series_by_name(self, name):
        """Delete a series by its name from the fseries table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('DELETE FROM fseries WHERE name = %s;', (name,))
            connection.commit()
        finally:
            connection.close()

