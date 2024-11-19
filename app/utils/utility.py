import psycopg2
from psycopg2 import sql
import os

def connect_db():
    """Connect to the database and return the connection object."""
    try:
        conn = psycopg2.connect(
            dbname='postgres',
            user='batrani',
            password="os.getenv("DB_PASSWORD")",
            host='localhost',
            port='5432'
        )
        return conn
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        return None
