from flask import Flask
from api_episode import api_episode_bp

app = Flask(__name__)

# Register the episodes blueprint
app.register_blueprint(api_episode_bp, url_prefix='/episodes')

if __name__ == '__main__':
    app.run(debug=True)
