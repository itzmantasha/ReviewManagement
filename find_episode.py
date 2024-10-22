import json
from utility import load_data_from_json

def find_episode():
    episode_id = int(input("Enter episode ID to find: "))
    episodes = load_data_from_json("episodes.json")
    for episode in episodes:
        if episode['episode_id'] == episode_id:
            print(json.dumps(episode, indent=4))
            return
    
    print("Episode not found.")