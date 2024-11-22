import uuid


class Season:
    def __init__(self, season_id=None, name=None, number=None, rating=None, description=None, review=None, link=None):
        # If season_id is not provided, generate a UUID object
        self.season_id = season_id or uuid.uuid4()  # Generate UUID if season_id is not provided

        self.name = name
        self.number = number
        self.rating = rating
        self.description = description
        self.review = review
        self.link = link

    def to_dict(self):
        return {
            "season_id": str(self.season_id),  # Convert UUID to string when returning as a dictionary
            "name": self.name,
            "number": self.number,
            "rating": self.rating,
            "description": self.description,
            "review": self.review,
            "link": self.link
        }
