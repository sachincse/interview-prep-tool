from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from .config import Config  # <--- CHANGED HERE

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app) # Enable CORS for all routes

    from .routes import bp # <--- CHANGED HERE
    app.register_blueprint(bp)

    return app