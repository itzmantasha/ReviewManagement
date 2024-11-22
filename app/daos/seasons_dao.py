import os
import uuid
import psycopg2
from models.seasons import Season

class SeasonsDAO:
    def __init__(self):
        """Initializes the SeasonsDAO with environment-based database connection parameters."""
        self.db_name = os.getenv('DB_NAME', 'postgres')
        self.db_user = os.getenv('DB_USER', 'postgres')
        self.db_password = os.getenv('POSTGRES_PASSWORD')
        self.db_host = os.getenv('DB_HOST', 'localhost')
        self.db_port = os.getenv('DB_PORT', '5432')
        self.create_table_if_not_exists()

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

    def create_table_if_not_exists(self):
        """Create the seasons table if it doesn't exist."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS seasons (
                    season_id UUID PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    number INT NOT NULL,
                    rating NUMERIC(2, 1),
                    description TEXT,
                    review TEXT,
                    link VARCHAR(255) NOT NULL
                );
            ''')
            connection.commit()
        finally:
            connection.close()

    def add_season(self, season):
        """Add a new season to the seasons database table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            season_id = uuid.uuid4()  # Generate a new UUID for season_id
            cursor.execute('''
                INSERT INTO seasons (season_id, name, number, rating, description, review, link)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            ''', (str(season_id), season.name, season.number, season.rating, season.description, season.review, season.link))
            connection.commit()
        finally:
            connection.close()

    def get_season(self, season_id):
        """Fetch a season by its season_id from the seasons table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('SELECT * FROM seasons WHERE season_id = %s', (str(season_id),))
            row = cursor.fetchone()
            if row:
                return Season(*row)  # Unpacks the tuple to match the constructor's arguments
            return None
        finally:
            connection.close()

    def update_season(self, season_id, season_data):
        """Update an existing season in the seasons table by season_id."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()

            # Create a list of fields that will be updated
            update_fields = []
            update_values = []

            # Check each field in the season_data and prepare the update fields and values
            if 'name' in season_data:
                update_fields.append("name = %s")
                update_values.append(season_data['name'])
            if 'number' in season_data:
                update_fields.append("number = %s")
                update_values.append(season_data['number'])
            if 'rating' in season_data:
                update_fields.append("rating = %s")
                update_values.append(season_data['rating'])
            if 'description' in season_data:
                update_fields.append("description = %s")
                update_values.append(season_data['description'])
            if 'review' in season_data:
                update_fields.append("review = %s")
                update_values.append(season_data['review'])
            if 'link' in season_data:
                update_fields.append("link = %s")
                update_values.append(season_data['link'])

            update_values.append(str(season_id))

            # Create the SQL update query with dynamic fields
            query = f"UPDATE seasons SET {', '.join(update_fields)} WHERE season_id = %s RETURNING *;"

            cursor.execute(query, tuple(update_values))
            updated_season = cursor.fetchone()
            connection.commit()

            return Season(*updated_season) if updated_season else None
        finally:
            connection.close()

    def delete_season(self, season_id):
        """Delete a season by its season_id from the seasons table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('DELETE FROM seasons WHERE season_id = %s', (str(season_id),))
            connection.commit()
        finally:
            connection.close()

    def close(self):
        """Closes the database connection."""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
