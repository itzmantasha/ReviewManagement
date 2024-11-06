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

def create_table():
    """Create the reviews table."""
    conn = create_connection()
    cur = conn.cursor()
    
    # SQL query to create the reviews table
    create_table_query = '''
    CREATE TABLE IF NOT EXISTS reviews (
        unique_id VARCHAR(50) PRIMARY KEY,
        title VARCHAR(255),
        content_type VARCHAR(50),
        rating REAL,
        review_text TEXT,
        reviewer VARCHAR(100),
        platform VARCHAR(100),
        review_date DATE
    );
    '''
    
    cur.execute(create_table_query)
    conn.commit()
    
    print("Table 'reviews' created successfully.")
    cur.close()
    conn.close()


create_table()
