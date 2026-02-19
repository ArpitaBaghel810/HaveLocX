from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

# Create extensions
db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()

# Create app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SECRET_KEY'] = 'test-key'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize
db.init_app(app)
login_manager.init_app(app)
bcrypt.init_app(app)

# Define a simple model
class TestUser(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

print("✅ Extensions initialized")

with app.app_context():
    db.create_all()
    print("✅ Database tables created")
    print(f"✅ Database URI: {app.config['SQLALCHEMY_DATABASE_URI']}")

print("✅ Test passed!")
