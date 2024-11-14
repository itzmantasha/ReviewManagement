from flask import Flask
from app.api.routes import api_blueprint

app = Flask(__name__)

# Register the API routes
app.register_blueprint(api_blueprint)

if __name__ == "__main__":
    app.run(debug=True)
