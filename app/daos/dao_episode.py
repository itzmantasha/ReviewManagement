import os
import uuid
import psycopg2

class EpisodeDAO:
    def __init__(self):
        self.db_name = os.getenv('DB_NAME', 'postgres')
        self.db_user = os.getenv('DB_USER', 'postgres')
        self.db_password = os.getenv('POSTGRES_PASSWORD')
        self.db_host = os.getenv('DB_HOST', 'localhost')
        self.db_port = os.getenv('DB_PORT', '5432')

    def create_connection(self):
        """Create a connection to the PostgreSQL database."""
        return psycopg2.connect(
            dbname=self.db_name,
            user=self.db_user,
            password=self.db_password,
            host=self.db_host,
            port=self.db_port
        )

    def create_episode(self, episode, series_id):
        """Add a new episode to the episodes table."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            episode_id = uuid.uuid4()
            cursor.execute('''
                INSERT INTO episodes (episode_id, series_id, title, season, episode_number, duration, description)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            ''', (str(episode_id), str(series_id), episode.title, episode.season, 
                  episode.episode_number, episode.duration, episode.description))
            connection.commit()
        finally:
            connection.close()

    def find_episode(self, episode_id):
        """Retrieve an episode by episode_id."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('SELECT * FROM episodes WHERE episode_id = %s', (str(episode_id),))
            return cursor.fetchone()
        finally:
            connection.close()

    def update_episode(self, episode_id, updated_data):
        """Update an episode's details by episode_id."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            update_fields = []
            update_values = []
            
            if 'title' in updated_data:
                update_fields.append("title = %s")
                update_values.append(updated_data['title'])
            if 'season' in updated_data:
                update_fields.append("season = %s")
                update_values.append(updated_data['season'])
            if 'episode_number' in updated_data:
                update_fields.append("episode_number = %s")
                update_values.append(updated_data['episode_number'])
            if 'duration' in updated_data:
                update_fields.append("duration = %s")
                update_values.append(updated_data['duration'])
            if 'description' in updated_data:
                update_fields.append("description = %s")
                update_values.append(updated_data['description'])
            
            update_values.append(str(episode_id))
            query = f"UPDATE episodes SET {', '.join(update_fields)} WHERE episode_id = %s"
            cursor.execute(query, tuple(update_values))
            connection.commit()
        finally:
            connection.close()

    def delete_episode(self, episode_id):
        """Delete an episode by episode_id."""
        connection = self.create_connection()
        try:
            cursor = connection.cursor()
            cursor.execute('DELETE FROM episodes WHERE episode_id = %s', (str(episode_id),))
            connection.commit()
        finally:
            connection.close()