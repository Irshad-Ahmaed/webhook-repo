from flask import Flask, render_template
from config import MONGO_URI, DB_NAME
from pymongo import MongoClient
from app.webhook.routes import webhook
from app.routes.api import api_bp

# Creating our flask app
def create_app():
    # App factory and configuration
    # Use package-local templates and static folders
    app = Flask(__name__)
    
    # Connect to MongoDB
    client = MongoClient(MONGO_URI)
    db = client[DB_NAME]
    app.db = db
    
    # Register blueprints for routes
    app.register_blueprint(webhook)
    app.register_blueprint(api_bp)
    
    @app.route("/")
    def home():
        # Serve the homepage UI
        return render_template("index.html")
    
    return app
