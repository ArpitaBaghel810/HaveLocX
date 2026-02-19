from flask_login import UserMixin
from datetime import datetime
from app.extensions import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return Student.query.get(int(user_id))

class Student(db.Model, UserMixin):
    __tablename__ = 'students'
    
    # Basic Information
    id = db.Column(db.Integer, primary_key=True)
    profile_pic = db.Column(db.String(200), default='default.png')
    
    # Name Fields
    full_name = db.Column(db.String(100), nullable=False)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    
    # Authentication
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    
    # College Details
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    branch = db.Column(db.String(100))
    course = db.Column(db.String(100))
    college = db.Column(db.String(200), default='SRM IST-Ghaziabad')
    passed_out_year = db.Column(db.Integer)
    
    # Personal Details
    gender = db.Column(db.String(20))
    birthday = db.Column(db.Date)
    religion = db.Column(db.String(50))
    category = db.Column(db.String(50))
    person_with_disability = db.Column(db.Boolean, default=False)
    differently_abled = db.Column(db.Boolean, default=False)
    
    # Placement Related
    placement_cycle = db.Column(db.String(50), default='Placement Cycle 2027-2028')
    career_path = db.Column(db.String(100), default='Interested For Placement')
    is_eligible = db.Column(db.Boolean, default=False)
    student_status = db.Column(db.String(50), default='INTERESTED_FOR_PLACEMENT')
    enrolled = db.Column(db.Boolean, default=False)
    
    # Admission Details
    admission_through = db.Column(db.String(100))
    rank = db.Column(db.Integer)
    
    # Verification Status
    is_verified = db.Column(db.Boolean, default=False)
    verification_status = db.Column(db.String(50), default='UnVerified')
    verified_on = db.Column(db.DateTime)
    verified_by = db.Column(db.String(100))
    
    # Attendance & RFID
    academics_attendance = db.Column(db.Float, default=0.0)
    tp_attendance = db.Column(db.Float, default=0.0)
    rfid = db.Column(db.String(50))
    
    # Registration Details
    registered = db.Column(db.Boolean, default=True)
    registered_on = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Skills
    skills = db.Column(db.Text, default='')
    
    # New Sections (will be stored as JSON)
    work_experience = db.Column(db.JSON, default=[])
    projects = db.Column(db.JSON, default=[])
    awards = db.Column(db.JSON, default=[])
    certifications = db.Column(db.JSON, default=[])
    competitions = db.Column(db.JSON, default=[])
    conferences = db.Column(db.JSON, default=[])
    test_scores = db.Column(db.JSON, default=[])
    patents = db.Column(db.JSON, default=[])
    publications = db.Column(db.JSON, default=[])
    scholarships = db.Column(db.JSON, default=[])
    volunteering = db.Column(db.JSON, default=[])
    extra_curricular = db.Column(db.JSON, default=[])
    write_ups = db.Column(db.JSON, default=[])
    career_breaks = db.Column(db.JSON, default=[])
    social_media = db.Column(db.JSON, default={})
    languages = db.Column(db.JSON, default=[])
    
    # Relationships
    applications = db.relationship('Application', backref='student', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"Student('{self.full_name}', '{self.roll_number}')"
    
    def get_skills_list(self):
        return [skill.strip() for skill in self.skills.split(',') if skill.strip()]
    
    def get_verified_status_color(self):
        if self.is_verified:
            return 'verified'
        elif self.verification_status == 'Requested':
            return 'pending'
        else:
            return 'unverified'

class Company(db.Model):
    __tablename__ = 'companies'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    logo = db.Column(db.String(200), default='company-default.png')
    package = db.Column(db.Integer)
    required_skills = db.Column(db.Text)
    eligibility_criteria = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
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
