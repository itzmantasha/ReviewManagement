from flask import request, jsonify
from utility import get_db_connection

def update_episode():
    episode_id = request.args.get('episode_id')
    data = request.get_json()

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE episodes SET title = %s, description = %s, duration = %s, release_date = %s WHERE episode_id = %s',
        (data['title'], data['description'], data['duration'], data['release_date'], episode_id)
    )
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"message": "Episode updated successfully"}), 200