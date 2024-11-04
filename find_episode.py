import json
from flask import request, jsonify
from utility import get_db_connection
from psycopg2.extras import RealDictCursor

def find_episode():
    episode_id = request.args.get('episode_id')

    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute('SELECT * FROM episodes WHERE episode_id = %s', (episode_id,))
    episode = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if episode:
        return jsonify(episode), 200
    else:
        return jsonify({"message": "Episode not found"}), 404
    


    