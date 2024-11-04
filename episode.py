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

    @classmethod
    def from_dict(cls, data):
        """Create an Episode object from a dictionary."""
        return cls(
            episode_id=data.get("episode_id"),
            title=data["title"],
            description=data["description"],
            duration=data["duration"],
            release_date=data["release_date"]
        )