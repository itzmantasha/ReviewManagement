# db.py
import psycopg2

def create_connection():
    """Connect to the PostgreSQL database and return a connection object."""
    try:
        conn = psycopg2.connect(
            dbname='postgres',        # Replace with your database name
            user='batrani',          # Replace with your database user
            password='Kavitha@123',   # Replace with your database password
            host='localhost',         # Replace with your host (localhost or an IP address)
            port='5432'               # Replace with your port (default is 5432 for PostgreSQL)
        )
        print("Connection established")
        return conn
    except Exception as e:
        print(f"Error: {e}")
        return None
