
import psycopg2

def create_connection():
    """Connect to the PostgreSQL database and return a connection object."""
    try:
         
        conn = psycopg2.connect(
            dbname="review_db",
            user="ganesh",
            password="",
            host="localhost",
            port="5432"
        )
        return conn
    except Exception as e:
        print(f"Error: {e}")
        return None
