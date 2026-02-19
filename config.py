import os

class Config:
    SECRET_KEY = 'your-secret-key'

    # Database Configuration
    SQLALCHEMY_DATABASE_URI = 'sqlite:///hireinsight.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # File upload settings
    UPLOAD_FOLDER = os.path.join('app', 'static', 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
