from flask import request, jsonify
from utility import get_db_connection

def delete_episode():
    episode_id = request.args.get('episode_id')

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM episodes WHERE episode_id = %s', (episode_id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return jsonify({"message": "Episode deleted successfully"}), 200