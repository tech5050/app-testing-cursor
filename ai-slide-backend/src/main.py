#!/usr/bin/env python3
"""
AI Slide Generator Backend
Main Flask application entry point
"""

from flask import Flask
from flask_cors import CORS
import os
import sys

# Add parent directory to Python path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

from routes.slides import slides_bp
from routes.user import user_bp

def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)
    
    # Enable CORS for all routes
    CORS(app, origins=["http://localhost:5173", "http://127.0.0.1:5173"])
    
    # Configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DEBUG'] = True
    
    # Register blueprints
    app.register_blueprint(slides_bp, url_prefix='/api/slides')
    app.register_blueprint(user_bp, url_prefix='/api/user')
    
    # Health check endpoint
    @app.route('/api/health')
    def health_check():
        return {'status': 'healthy', 'message': 'AI Slide Generator Backend is running'}
    
    return app

if __name__ == '__main__':
    app = create_app()
    print("🚀 Starting AI Slide Generator Backend...")
    print("📍 Backend running on: http://localhost:5000")
    print("🔗 Frontend should be on: http://localhost:5173")
    app.run(host='0.0.0.0', port=5000, debug=True)