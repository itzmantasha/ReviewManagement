from utility import load_data_from_json, save_data_to_json

def update_episode():
    episode_id = int(input("Enter episode ID to update: "))
    episodes = load_data_from_json("episodes.json")
    for episode in episodes:
        if episode['episode_id'] == episode_id:
            title = input(f"Enter new title (current: {episode['title']}): ") or episode['title']
            description = input(f"Enter new description (current: {episode['description']}): ") or episode['description']
            duration = input(f"Enter new duration (in minutes, current: {episode['duration']}): ") or episode['duration']
            release_date = input(f"Enter new release date (YYYY-MM-DD, current: {episode['release_date']}): ") or episode['release_date']
            
            episode.update({
                'title': title,
                'description': description,
                'duration': int(duration),
                'release_date': release_date
            })
            save_data_to_json(episodes, "episodes.json")
            print("Episode updated successfully.")
            return
    
    print("Episode not found.")