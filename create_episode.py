from flask import request, jsonify
from episode import Episode
from utility import get_db_connection

def create_episode():
    data = request.get_json()
    episode = Episode.from_dict(data)

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO episodes (title, description, duration, release_date) VALUES (%s, %s, %s, %s) RETURNING episode_id',
        (episode.title, episode.description, episode.duration, episode.release_date)
    )
    episode_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"episode_id": episode_id}), 201