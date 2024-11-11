import uuid

class Episode:
    def _init_(self, title, season, episode_number, duration, description):
        # Automatically generate a unique UUID for the episode_id
        self.episode_id = str(uuid.uuid4())  # Generate a UUID and convert it to a string
        self.title = title
        self.season = season
        self.episode_number = episode_number
        self.duration = duration
        self.description = description

    def to_dict(self):
        return {
            'episode_id': self.episode_id,
            'title': self.title,
            'season': self.season,
            'episode_number': self.episode_number,
            'duration': self.duration,
            'description': self.description
        }