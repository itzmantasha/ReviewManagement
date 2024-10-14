import json
import os
from datetime import datetime

class Review:
    def __init__(self, title, content_type, rating, review_text, reviewer, platform, review_date=None):
        self.title = title
        self.content_type = content_type
        self.rating = rating
        self.review_text = review_text
        self.reviewer = reviewer
        self.platform = platform
        self.review_date = review_date or datetime.now().strftime("%Y-%m-%d")
    
    def to_dict(self):
        """Convert the review object to a dictionary."""
        return {
            "title": self.title,
            "content_type": self.content_type,
            "rating": self.rating,
            "review_text": self.review_text,
            "reviewer": self.reviewer,
            "platform": self.platform,
            "review_date": self.review_date
        }

def load_reviews_from_json(filename="reviews.json"):
    """Load existing reviews from the JSON file if it exists."""
    if os.path.exists(filename):
        with open(filename, 'r') as json_file:
            try:
                return json.load(json_file)
            except json.JSONDecodeError:
                return []
    return []

def save_reviews_to_json(reviews, filename="reviews.json"):
    """Save new reviews to the JSON file without losing existing ones."""
    existing_reviews = load_reviews_from_json(filename)  # Load existing reviews

    # Convert the new review objects to dictionaries and add to existing reviews
    new_reviews_list = [review.to_dict() for review in reviews]
    
    # Combine old and new reviews
    updated_reviews = existing_reviews + new_reviews_list
    
    # Save the combined reviews back to the file
    with open(filename, 'w') as json_file:
        json.dump(updated_reviews, json_file, indent=4)

def create_reviews():
    # Comment out review1 and review2 when adding a new review
    review1 = Review(
        title="Inception",
        content_type="Movie",
        rating=9,
        review_text="A mind-bending thriller with stunning visuals.",
        reviewer="John Doe",
        platform="Netflix"
    )
    
    review2 = Review(
        title="Breaking Bad - Pilot",
        content_type="Episode",
        rating=10,
        review_text="One of the best TV series openers ever.",
        reviewer="Jane Smith",
        platform="Prime Video"
    )
    
    # review3 = Review(
    #     title="The Matrix",
    #     content_type="Movie",
    #     rating=8,
    #     review_text="A groundbreaking sci-fi film with stunning effects.",
    #     reviewer="Alice Brown",
    #     platform="HBO Max"
    # )
    # review4 = Review(
    #     title="WAR",
    #     content_type="Movie",
    #     rating=9,
    #     review_text="A groundbreaking sci-fi film with stunning effects.",
    #     reviewer="Alice Brown",
    #     platform="PRIME"
    # )
    
    # Return a list of new reviews
    reviews = [review1 , review2]
    return reviews

if __name__ == "__main__":
    reviews = create_reviews()
    save_reviews_to_json(reviews)
    print("Reviews saved/updated in reviews.json")
