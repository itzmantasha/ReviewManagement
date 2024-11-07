

import uuid

class Series:
    def __init__(self, name, genre, cast, director, seasons, description, language, availability, release_year, country, duration, awards):
        # Automatically generate a unique UUID for the series_id
        self.series_id = str(uuid.uuid4())  # Generate a UUID and convert it to a string
        self.name = name
        self.genre = genre
        self.cast_members = cast
        self.director = director
        self.seasons = seasons
        self.description = description
        self.language = language
        self.availability = availability
        self.release_year = release_year
        self.country = country
        self.duration = duration
        self.awards = awards

    def to_dict(self):
            return {

            'series_id': self.series_id,
            'name': self.name,
            'genre': self.genre,
            'cast_members': self.cast_members,
            'director': self.director,
            'seasons': self.seasons,
            'description': self.description,
            'language': self.language,
            'availability': self.availability,
            'release_year': self.release_year,
            'country': self.country,
            'duration': self.duration,
            'awards': self.awards
        }
