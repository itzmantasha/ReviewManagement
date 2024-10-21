import json
from episode import Episode

def load_episodes_from_json(filename="episodes.json"):
    try:
        with open(filename, 'r') as json_file:
            episodes_list = json.load(json_file)
            return [Episode.from_dict(episode) for episode in episodes_list]
    except FileNotFoundError:
        return []

def save_episodes_to_json(episodes, filename="episodes.json"):
    episodes_list = [episode.to_dict() for episode in episodes]
    
    with open(filename, 'w') as json_file:
        json.dump(episodes_list, json_file, indent=4)