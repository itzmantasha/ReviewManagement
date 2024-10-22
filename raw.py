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
        title="Aarambh",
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

'''import json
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


def create_episodes():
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
    
    episodes = [episode1, episode2]
    return episodes

def save_episodes_to_json(episodes, filename="episodes.json"):
    episodes_list = [episode.to_dict() for episode in episodes]
    
    with open(filename, 'w') as json_file:
        json.dump(episodes_list, json_file, indent=4)

if __name__ == "__main__":
    episodes = create_episodes()
    save_episodes_to_json(episodes)
    print("Episodes saved to episodes.json")


 import json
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

def create_episodes():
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
    
    episodes = [episode1, episode2]
    return episodes

def load_episodes_from_json(filename="episodes.json"):
    try:
        with open(filename, 'r') as json_file:
            episodes_list = json.load(json_file)
            return [Episode(**episode) for episode in episodes_list]
    except FileNotFoundError:
        return []

def save_episodes_to_json(episodes, filename="episodes.json"):
    episodes_list = [episode.to_dict() for episode in episodes]
    
    with open(filename, 'w') as json_file:
        json.dump(episodes_list, json_file, indent=4)

def add_new_episode(episode, filename="episodes.json"):
    episodes = load_episodes_from_json(filename)
    episodes.append(episode)
    save_episodes_to_json(episodes, filename)

if __name__ == "__main__":
    # Load existing episodes
    existing_episodes = load_episodes_from_json()
    
    # Create new episodes
    new_episodes = create_episodes()
    
    # Add new episodes to existing data and save
    for new_episode in new_episodes:
        add_new_episode(new_episode)
    
    print("Episodes have been updated and saved to episodes.json")
    
    
    
    
    
    
    
    
    [14/10/24, 4:08:12 PM] ~Zuby✨: class Episode:
    def _init_(self, title, description, season, episode_number):
        self.title = title
        self.description = description
        self.season = season
        self.episode_number = episode_number

    def _repr_(self):
        return f"Episode({self.title}, S{self.season}E{self.episode_number})"
[14/10/24, 4:08:12 PM] ~Zuby✨: from episode import Episode

class EpisodeInsert:
    def _init_(self, episodes):
        self.episodes = episodes

    def add_episode(self, episode):
        self.episodes.append(episode)
[14/10/24, 4:08:12 PM] ~Zuby✨: class EpisodeSearch:
    def _init_(self, episodes):
        self.episodes = episodes

    def find_episode(self, title):
        for episode in self.episodes:
            if episode.title.lower() == title.lower():
                return episode
        return None
[14/10/24, 4:08:13 PM] ~Zuby✨: class EpisodeDelete:
    def _init_(self, episodes):
        self.episodes = episodes

    def remove_episode(self, episode):
        if episode in self.episodes:
            self.episodes.remove(episode)
[14/10/24, 4:08:13 PM] ~Zuby✨: class EpisodeUtility:
    def _init_(self, episodes):
        self.episodes = episodes

    def list_episodes(self):
        return self.episodes
[14/10/24, 4:08:14 PM] ~Zuby✨: from episode import Episode
from insert import EpisodeInsert
from delete import EpisodeDelete
from search import EpisodeSearch
from utility import EpisodeUtility

if _name_ == "_main_":
    episodes = []

    # Insert episodes
    insert_manager = EpisodeInsert(episodes)
    insert_manager.add_episode(Episode("Pilot", "The first episode", 1, 1))
    insert_manager.add_episode(Episode("Second Episode", "The second episode", 1, 2))

    # List episodes
    utility_manager = EpisodeUtility(episodes)
    print("Episodes:", utility_manager.list_episodes())

    # Search for an episode
    search_manager = EpisodeSearch(episodes)
    found_episode = search_manager.find_episode("Pilot")
    print("Found:", found_episode)

    # Delete an episode
    delete_manager = EpisodeDelete(episodes)
    delete_manager.remove_episode(found_episode)
    print("Episodes after deletion:", utility_manager.list_episodes())
    '''