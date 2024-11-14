import uuid

class Episode:
    def __init__(self, title, description, duration, release_date, episode_uuid=None):
        self.episode_uuid = episode_uuid or str(uuid.uuid4())  # Generate a UUID if not provided
        self.title = title
        self.description = description
        self.duration = duration
        self.release_date = release_date

    @classmethod
    def from_dict(cls, data):
        """Create an Episode object from a dictionary"""
        return cls(
            title=data['title'],
            description=data['description'],
            duration=data['duration'],
            release_date=data['release_date'],
            episode_uuid=data.get('episode_uuid')  # UUID may or may not be provided
        )
    
    def to_dict(self):
        """Convert the Episode object into a dictionary representation"""
        return {
            'episode_uuid': self.episode_uuid,
            'title': self.title,
            'description': self.description,
            'duration': self.duration,
            'release_date': self.release_date
        }
