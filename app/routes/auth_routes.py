from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from app.extensions import db, bcrypt
from app.models import Student
from datetime import datetime

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('student.dashboard'))
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        student = Student.query.filter_by(email=email).first()
        
        if student and bcrypt.check_password_hash(student.password, password):
            login_user(student)
            flash(f'Welcome back, {student.full_name or student.email}!', 'success')
            return redirect(url_for('student.dashboard'))
        else:
            flash('Login failed. Check email and password.', 'danger')
    
    return render_template('auth/login.html')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('student.dashboard'))
    
    if request.method == 'POST':
        # Get form data
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        roll_number = request.form.get('roll_number', '')
        
        # Optional fields
        branch = request.form.get('branch', '')
        course = request.form.get('course', '')
        college = request.form.get('college', 'SRM IST-Ghaziabad')
        passed_out_year = request.form.get('passed_out_year', 2028)
        gender = request.form.get('gender', '')
        birthday = request.form.get('birthday', '')
        skills = request.form.get('skills', '')
        
        # Check if user exists
        existing = Student.query.filter_by(email=email).first()
        if existing:
            flash('Email already registered. Please login.', 'danger')
            return redirect(url_for('auth.login'))
        
        # Check if roll number exists
        existing_roll = Student.query.filter_by(roll_number=roll_number).first()
        if existing_roll and roll_number:
            flash('Roll number already registered.', 'danger')
            return redirect(url_for('auth.register'))
        
        # Hash password and create user
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        
        student = Student(
            full_name=full_name,
            email=email,
            password=hashed_password,
            roll_number=roll_number,
            branch=branch,
            course=course,
            college=college,
            passed_out_year=int(passed_out_year) if passed_out_year else 2028,
            gender=gender,
            birthday=birthday,
            skills=skills,
            verification_status='UnVerified',
            registered_on=datetime.utcnow()
        )
        
        db.session.add(student)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html')

@bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
