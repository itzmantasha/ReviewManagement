import uuid
import psycopg2
from models.seasons import Season

# Database connection function
def create_connection():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(
            dbname="postgres",
            user="chandana_ginjala",
            password="Chandana3!",
            host="localhost",
            port="5432"
        )
        return conn
    except Exception as e:
        print(f"Error: {e}")
        return None

class SeasonsDAO:
    def __init__(self):
        """Initializes the DAO with a database connection and creates a cursor."""
        self.connection = create_connection()
        if not self.connection:
            raise Exception("Failed to connect to the database.")
        self.cursor = self.connection.cursor()
        self.create_table_if_not_exists()

    def create_table_if_not_exists(self):
        """Creates the seasons table if it does not exist."""
        query = """
        CREATE TABLE IF NOT EXISTS seasons (
            season_id UUID PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            number INT NOT NULL,
            rating NUMERIC(2, 1),
            description TEXT,
            review TEXT,
            link VARCHAR(255) NOT NULL
        );
        """
        self.cursor.execute(query)
        self.connection.commit()

    def add_season(self, season):
        """Adds a new season to the database."""
        query = """
        INSERT INTO seasons (season_id, name, number, rating, description, review, link)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        self.cursor.execute(query, (
            str(season.season_id),
            season.name,
            season.number,
            season.rating,
            season.description,
            season.review,
            season.link
        ))
        self.connection.commit()

    def get_season(self, season_id):
        """Fetches a season by its season_id."""
        query = "SELECT * FROM seasons WHERE season_id = %s"
        self.cursor.execute(query, (str(season_id),))
        result = self.cursor.fetchone()
        return Season(*result) if result else None

    def update_season(self, season_id, season_data):
        """Updates an existing season in the database."""
        current_season = self.get_season(season_id)
        if not current_season:
            return None

        # Update the current season's data with the provided data
        updated_data = current_season.__dict__.copy()
        updated_data.update({k: v for k, v in season_data.items() if v is not None})

        # Construct the SQL update query dynamically
        fields = ", ".join(f"{key} = %s" for key in season_data.keys())
        query = f"UPDATE seasons SET {fields} WHERE season_id = %s RETURNING *;"

        # Prepare values for the query execution
        values = list(season_data.values()) + [str(season_id)]
        self.cursor.execute(query, values)
        updated_season = self.cursor.fetchone()
        self.connection.commit()
        return Season(*updated_season) if updated_season else None

    def delete_season(self, season_id):
        """Deletes a season from the database."""
        query = "DELETE FROM seasons WHERE season_id = %s"
        self.cursor.execute(query, (str(season_id),))
        self.connection.commit()

    def close(self):
        """Closes the database connection and cursor."""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
