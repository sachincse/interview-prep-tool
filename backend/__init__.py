from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from datetime import timedelta
from .config import Config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(test_config=None):
    app = Flask(__name__)
    
    if test_config is None:
        app.config.from_object(Config)
    else:
        app.config.update(test_config)
    
    # Set up JWT configuration
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=1)
    app.config['JWT_ERROR_MESSAGE_KEY'] = 'error'

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app)
    
    # JWT error handlers
    @jwt.invalid_token_loader
    def invalid_token_callback(error):
        print(f"Invalid token error: {error}")
        return jsonify({"error": "Invalid token"}), 422
        
    @jwt.expired_token_loader
    def expired_token_callback(jwt_header, jwt_payload):
        print(f"Expired token payload: {jwt_payload}")
        return jsonify({"error": "Token has expired"}), 422
        
    @jwt.unauthorized_loader
    def missing_token_callback(error):
        print(f"Missing token error: {error}")
        return jsonify({"error": "Missing token"}), 401

    # Register blueprints
    from .routes.auth import auth
    from .routes.companies import companies
    from .routes.jobs import jobs
    from .routes.notes import notes
    
    app.register_blueprint(auth, url_prefix='/api/auth')
    app.register_blueprint(companies, url_prefix='/api/companies')
    app.register_blueprint(jobs, url_prefix='/api/jobs')
    app.register_blueprint(notes, url_prefix='/api/notes')

    @app.route('/')
    def hello():
        return {'message': 'Welcome to Interview Notes API!'}

    return app