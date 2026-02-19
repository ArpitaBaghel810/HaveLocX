from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# Single instances - these will be imported everywhere
db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()
