from flask_login import UserMixin
from datetime import datetime
from app.extensions import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return Student.query.get(int(user_id))

class Student(db.Model, UserMixin):
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    skills = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    applications = db.relationship('Application', backref='student', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"Student('{self.name}', '{self.email}')"
    
    def get_skills_list(self):
        return [skill.strip() for skill in self.skills.split(',') if skill.strip()]

class Company(db.Model):
    __tablename__ = 'companies'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    package = db.Column(db.Integer)
    required_skills = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    applications = db.relationship('Application', backref='company', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"Company('{self.name}', '{self.package}')"
    
    def get_required_skills_list(self):
        return [skill.strip() for skill in self.required_skills.split(',') if skill.strip()]

class Application(db.Model):
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)
    status = db.Column(db.String(50), default='Applied')
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Ensure one student can apply to a company only once
    __table_args__ = (db.UniqueConstraint('student_id', 'company_id', name='unique_application'),)
    
    def __repr__(self):
        return f"Application('Student: {self.student_id}', 'Company: {self.company_id}')"

class DuplicateLog(db.Model):
    __tablename__ = 'duplicate_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer)
    company_id = db.Column(db.Integer)
    attempted_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"DuplicateLog('Student: {self.student_id}', 'Company: {self.company_id}')"
