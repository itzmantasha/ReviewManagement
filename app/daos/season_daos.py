import psycopg2
from psycopg2 import sql

def connect_db():
    """Establishes a connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(
            host="localhost",  # e.g., "localhost"
            database="postgres",  # e.g., "mydatabase"
            user="chandana_ginjala",  # e.g., "postgres"
            password="Chandana3!"  # your database password
        )
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

def load_season_data():
    """Loads all season data from the database."""
    conn = connect_db()
    if conn is None:
        return []  # Return empty list if connection failed

    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM chandana")
            data = cursor.fetchall()
            # Map fetched data to dictionary format
            return [dict(zip([desc[0] for desc in cursor.description], row)) for row in data]
    except Exception as e:
        print(f"Error loading season data: {e}")
        return []
    finally:
        conn.close()

def save_season_data(data):
    """Saves season data to the database, with upsert handling."""
    conn = connect_db()
    if conn is None:
        return  # Exit if connection failed

    try:
        with conn.cursor() as cursor:
            # Insert with ON CONFLICT for upsert operation on uniqueid
            insert_query = sql.SQL("""
                INSERT INTO chandana 
                (uniqueid, name, number, rating, description, review, link) 
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (uniqueid) DO UPDATE 
                SET name = EXCLUDED.name,
                    number = EXCLUDED.number,
                    rating = EXCLUDED.rating,
                    description = EXCLUDED.description,
                    review = EXCLUDED.review,
                    link = EXCLUDED.link
            """)

            # Iterate through each season in the data list and execute the query
            for season in data:
                cursor.execute(insert_query, (
                    season['uniqueid'],
                    season['name'],
                    season['number'],
                    season['rating'],
                    season['description'],
                    season['review'],
                    season['link']
                ))
            conn.commit()
            print("Season data saved successfully.")  # Confirmation message
    except Exception as e:
        print(f"Error saving season data: {e}")
    finally:
        conn.close()
