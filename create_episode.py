from episode import Episode
from utility import load_data_from_json, save_data_to_json

def create_episode():
    episode_id = int(input("Enter episode ID: "))
    title = input("Enter title: ")
    description = input("Enter description: ")
    duration = int(input("Enter duration (in minutes): "))
    release_date = input("Enter release date (YYYY-MM-DD) or leave blank for today: ")
    
    episode = Episode(
        episode_id=episode_id,
        title=title,
        description=description,
        duration=duration,
        release_date=release_date or None
    )
    
    episodes = load_data_from_json("episodes.json")
    episodes.append(episode.to_dict())
    save_data_to_json(episodes, "episodes.json")
    print("Episode created successfully.")