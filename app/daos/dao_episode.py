import psycopg2
import uuid
from psycopg2.extras import RealDictCursor
from episode import Episode

# Database connection details (update as needed)
DB_CONFIG = {
    'host': 'localhost',
    'database': 'your_db',
    'user': 'your_user',
    'password': 'your_password'
}

def get_db_connection():
    """Creates and returns a database connection"""
    return psycopg2.connect(
        host=DB_CONFIG['host'],
        database=DB_CONFIG['database'],
        user=DB_CONFIG['user'],
        password=DB_CONFIG['password']
    )

# Create a new episode in the database
def dao_create_episode(data):
    episode = Episode.from_dict(data)  # Convert input data into an Episode object
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO episodes (title, description, duration, release_date, episode_uuid) VALUES (%s, %s, %s, %s, %s) RETURNING episode_uuid',
        (episode.title, episode.description, episode.duration, episode.release_date, episode.episode_uuid)
    )
    episode_uuid = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    return episode_uuid

# Delete an episode by UUID
def dao_delete_episode(episode_uuid):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM episodes WHERE episode_uuid = %s', (episode_uuid,))
    conn.commit()
    cursor.close()
    conn.close()

# Find an episode by UUID
def dao_find_episode(episode_uuid):
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute('SELECT * FROM episodes WHERE episode_uuid = %s', (episode_uuid,))
    episode = cursor.fetchone()
    cursor.close()
    conn.close()
    return episode

# Update an episode by UUID
def dao_update_episode(episode_uuid, data):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE episodes SET title = %s, description = %s, duration = %s, release_date = %s WHERE episode_uuid = %s',
        (data['title'], data['description'], data['duration'], data['release_date'], episode_uuid)
    )
    conn.commit()
    cursor.close()
    conn.close()
