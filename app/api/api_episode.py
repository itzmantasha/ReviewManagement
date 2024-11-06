from flask import Flask
from create_episode import create_episode
from update_episode import update_episode
from delete_episode import delete_episode
from find_episode import find_episode

app = Flask(__name__)

@app.route('/episodes', methods=['POST'])
def create():
    return create_episode()

@app.route('/episodes', methods=['PUT'])
def update():
    return update_episode()

@app.route('/episodes', methods=['DELETE'])
def delete():
    return delete_episode()

@app.route('/episodes', methods=['GET'])
def find():
    return find_episode()

if __name__ == "__main__":
    app.run(debug=True)





    '''Create Episode:curl -X POST -H "Content-Type: application/json" -d '{"title": "New Episode", "description": "New episode description", "duration": 50, "release_date": "2022-01-01"}' http://127.0.0.1:5000/episodes
		•	Update Episode:curl -X PUT -H "Content-Type: application/json" -d '{"title": "Updated Episode", "description": "Updated description", "duration": 55, "release_date": "2022-01-02"}' "http://127.0.0.1:5000/episodes?episode_id=1"
		•	Delete Episode:curl -X DELETE "http://127.0.0.1:5000/episodes?episode_id=1"
		•	Find Episode:curl "http://127.0.0.1:5000/episodes?episode_id=2"'''