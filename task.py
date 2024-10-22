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
    """Save new episodes to the JSON file without losing existing ones."""
    existing_episodes = load_episodes_from_json(filename)  # Load existing episodes

    # Convert the new episode objects to dictionaries and add to existing episodes
    new_episodes_list = [episode.to_dict() for episode in episodes]
    
    # Combine old and new episodes
    updated_episodes = existing_episodes + new_episodes_list
    
    # Save the combined episodes back to the file
    with open(filename, 'w') as json_file:
        json.dump(updated_episodes, json_file, indent=4)

def create_episodes():
    # Comment out episode1 and episode2 when adding a new episode
    episode1 = Episode(
        episode_id=1,
        title="Pilot",
        description="The first episode of the series.",
        duration=42  # Duration in minutes
    )
    
    episode2 = Episode(
        episode_id=2,
        title="Second Episode",
        description="The second episode of the series.",
        duration=45  # Duration in minutes
    )
    
    # episode3 = Episode(
    #     episode_id=3,
    #     title="Third Episode",
    #     description="The third episode of the series.",
    #     duration=50  # Duration in minutes
    # )
    # episode4 = Episode(
    #     episode_id=4,
    #     title="Fourth Episode",
    #     description="The fourth episode of the series.",
    #     duration=48  # Duration in minutes
    # )
    
    # Return a list of new episodes
    episodes = [episode1, episode2]
    return episodes

if __name__ == "__main__":
    episodes = create_episodes()
    save_episodes_to_json(episodes)
    print("Episodes saved/updated in episodes.json")



