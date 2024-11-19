# main.py
from flask import Flask
from review_api import review_api

app = Flask(__name__)

# Register the review API blueprint
app.register_blueprint(review_api)

if __name__ == "__main__":
    app.run(debug=True)
    
