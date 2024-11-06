import os
import psycopg2

class SeriesDAO:
    def __init__(self):
        self.db_name = os.getenv('DB_NAME', 'postgres')
        self.db_user = os.getenv('DB_USER', 'batrani')
        self.db_password = os.getenv('DB_PASSWORD')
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
            cursor.execute('''
                INSERT INTO fseries (series_id, name, genre, cast_members, director, seasons, description, language, availability, release_year, country, duration, awards)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ''', (series.series_id, series.name, series.genre, series.cast_members, series.director, series.seasons,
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
            cursor.execute('SELECT * FROM fseries WHERE name = %s;', (name,))
            row = cursor.fetchone()
            return row  # Return the fetched series or None
        finally:
            connection.close()

    def update_series_by_name(self, name, updated_series):
        """Update an existing series in the fseries table by name."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('''
                UPDATE fseries SET genre = %s, cast_members = %s, director = %s, seasons = %s, 
                description = %s, language = %s, availability = %s, release_year = %s, country = %s, 
                duration = %s, awards = %s WHERE name = %s
            ''', (updated_series.genre, updated_series.cast_members, updated_series.director,
                  updated_series.seasons, updated_series.description, updated_series.language,
                  updated_series.availability, updated_series.release_year, updated_series.country,
                  updated_series.duration, updated_series.awards, name))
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
