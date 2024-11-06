import json
import os


class Season:
    def __init__(self, uniqueid, name, number, rating, description, review, link):
        self.uniqueid = uniqueid
        self.name = name
        self.number = number
        self.rating = rating
        self.description = description
        self.review = review
        self.link = link

    def to_dict(self):
        return {
            "uniqueid": self.uniqueid,
            "name": self.name,
            "number": self.number,
            "rating": self.rating,
            "description": self.description,
            "review": self.review,
            "link": self.link
        }
