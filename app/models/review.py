class Review:
    def __init__(self, unique_id, title, content_type, rating, review_text, reviewer, platform, review_date=None):
        if not (1 <= rating <= 10):  # Ensure rating is within valid range
            raise ValueError("Rating must be between 1 and 5")

        self.unique_id = unique_id
        self.title = title
        self.content_type = content_type
        self.rating = rating
        self.review_text = review_text
        self.reviewer = reviewer
        self.platform = platform
        self.review_date = review_date or datetime.now()

    def to_dict(self):
        """Convert the review object to a dictionary."""
        return {
            "unique_id": self.unique_id,
            "title": self.title,
            "content_type": self.content_type,
            "rating": self.rating,
            "review_text": self.review_text,
            "reviewer": self.reviewer,
            "platform": self.platform,
            "review_date": self.review_date.strftime("%Y-%m-%d")  # Ensure date is string formatted
        }
