import json
import os
from datetime import datetime

class Episode:
    def __init__(self, episode_id, title, description, duration, release_date=None):
        self.episode_id = episode_id
        self.title = title
        self.description = description
        self.duration = duration  # Duration in minutes
        self.release_date = release_date or datetime.now().strftime("%Y-%m-%d")
    
    def to_dict(self):
        """Convert the episode object to a dictionary."""
        return {
            "episode_id": self.episode_id,
            "title": self.title,
            "description": self.description,
            "duration": self.duration,
            "release_date": self.release_date
        }

def load_episodes_from_json(filename="episodes.json"):
    """Load existing episodes from the JSON file if it exists."""
    if os.path.exists(filename):
        with open(filename, 'r') as json_file:
            try:
                return json.load(json_file)
            except json.JSONDecodeError:
                return []
    return []

def save_episodes_to_json(episodes, filename="episodes.json"):
    """Save episodes to the JSON file."""
    with open(filename, 'w') as json_file:
        json.dump(episodes, json_file, indent=4)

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
    
    episodes = load_episodes_from_json()
    episodes.append(episode.to_dict())
    save_episodes_to_json(episodes)
    print("Episode created successfully.")

def update_episode():
    episode_id = int(input("Enter episode ID to update: "))
    episodes = load_episodes_from_json()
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
            save_episodes_to_json(episodes)
            print("Episode updated successfully.")
            return
    
    print("Episode not found.")

def delete_episode():
    episode_id = int(input("Enter episode ID to delete: "))
    episodes = load_episodes_from_json()
    episodes = [episode for episode in episodes if episode['episode_id'] != episode_id]
    save_episodes_to_json(episodes)
    print("Episode deleted successfully.")

def find_episode():
    episode_id = int(input("Enter episode ID to find: "))
    episodes = load_episodes_from_json()
    for episode in episodes:
        if episode['episode_id'] == episode_id:
            print(json.dumps(episode, indent=4))
            return
    
    print("Episode not found.")

def main():
    while True:
        print("\nOptions:")
        print("1. Create a new episode")
        print("2. Update an existing episode")
        print("3. Delete an episode")
        print("4. Find an episode")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            create_episode()
        elif choice == '2':
            update_episode()
        elif choice == '3':
            delete_episode()
        elif choice == '4':
            find_episode()
        elif choice == '5':
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()