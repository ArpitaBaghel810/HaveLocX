from flask import Flask
from config import Config

# Import extensions from the single source
from app.extensions import db, login_manager, bcrypt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions with app
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    
    # Login configuration
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please login to access this page'
    login_manager.login_message_category = 'info'
    
    # Create tables and admin user within app context
    with app.app_context():
        # Import models here (after db is initialized)
        from app import models
        
        # Create all tables
        db.create_all()
        print("✅ Database tables created!")
        
        # Create admin user if not exists
        from app.models import Student
        admin = Student.query.filter_by(email='admin@hireinsight.com').first()
        if not admin:
            admin = Student(
                full_name='Admin',
                email='admin@hireinsight.com',
                password=bcrypt.generate_password_hash('admin123').decode('utf-8'),
                skills='Admin',
                roll_number='ADMIN001',
                is_verified=True,
                verification_status='Verified'
            )
            db.session.add(admin)
            db.session.commit()
            print("✅ Admin user created!")
    
    # Register blueprints
    from app.routes import auth_routes, student_routes, admin_routes, company_routes
    
    app.register_blueprint(auth_routes.bp)
    app.register_blueprint(student_routes.bp)
    app.register_blueprint(admin_routes.bp)
    app.register_blueprint(company_routes.bp)
    
    return app
